from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from .config import settings
from .db import user_connection
from .security import current_user
from .workspace_routes import router as workspace_router
from .billing_routes import router as billing_router

app = FastAPI(title='FMCG360 API', version='0.2.0')
app.include_router(workspace_router)
app.include_router(billing_router)
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in settings.cors_origins.split(',') if x.strip()], allow_credentials=True, allow_methods=['GET','POST','OPTIONS'], allow_headers=['Authorization','Content-Type'])

class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    country_code: str = Field(default='BD', min_length=2, max_length=2)

@app.get('/health')
def health():
    return {'status':'ok','service':'fmcg360-api'}

@app.get('/api/v1/workspaces')
def list_workspaces(user_id: str = Depends(current_user)):
    with user_connection(user_id) as conn:
        rows = conn.execute("select c.id,c.name,c.country_code,m.role from public.companies c join public.company_members m on m.company_id=c.id where m.user_id=%s order by c.created_at",(user_id,)).fetchall()
    return {'items':rows}

@app.post('/api/v1/workspaces',status_code=201)
def create_workspace(payload: WorkspaceCreate,user_id: str = Depends(current_user)):
    with user_connection(user_id) as conn:
        row=conn.execute("insert into public.companies(name,country_code,owner_user_id) values(%s,%s,%s) returning id,name,country_code",(payload.name.strip(),payload.country_code.upper(),user_id)).fetchone()
        conn.execute("insert into public.company_members(company_id,user_id,role) values(%s,%s,'owner')",(row['id'],user_id))
    return row

@app.get('/api/v1/dashboard/summary')
def dashboard_summary(company_id: str,user_id: str = Depends(current_user)):
    # RLS validates membership. company_id is only a selector, never authorization.
    with user_connection(user_id) as conn:
        row=conn.execute("select coalesce(sum(revenue),0) as revenue,coalesce(sum(units),0) as units,coalesce(sum(gross_profit),0) as gross_profit from public.sales_records where company_id=%s",(company_id,)).fetchone()
    revenue=float(row['revenue']); profit=float(row['gross_profit'])
    return {**row,'gross_margin_pct':round(profit/revenue*100,2) if revenue else 0}

@app.post('/api/v1/sales/import-preview')
def import_preview(company_id: str,user_id: str = Depends(current_user)):
    # Upload is withheld until parsing, size limits and audit controls are ready.
    with user_connection(user_id) as conn:
        allowed=conn.execute("select 1 from public.company_members where company_id=%s and user_id=%s",(company_id,user_id)).fetchone()
    if not allowed:
        raise HTTPException(status_code=404,detail='Workspace not found')
    return {'status':'not_implemented','message':'Secure CSV import is a subsequent milestone.'}
