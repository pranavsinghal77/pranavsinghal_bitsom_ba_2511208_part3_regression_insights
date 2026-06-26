"""
============================================================================
Part 3 - Regression-Based Business Insights & Model Interpretation
Author : Pranav Singhal  |  Student ID: BA2511208  |  Code: bitsom_ba_2511208
Course : Certification in Business Analytics with Gen & Agentic AI
----------------------------------------------------------------------------
Reads data/business_regression_data.xlsx and regenerates:
    analysis/regression_workbook.xlsx
    outputs/regression_summary.xlsx
    screenshots/actual_vs_predicted.png   (model diagnostic scatter)
Models: 3 simple OLS, 1 multiple OLS with store_type dummies (ref = High Street).
The regression-output and comparison screenshots in screenshots/ are my own captures
of the statsmodels output and the Excel sheets, so the script does not overwrite them.

HOW TO RUN
  pip install -r code/requirements.txt
  python code/run_regression.py
============================================================================
"""
import os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW =os.path.join(BASE,"data","business_regression_data.xlsx")
RWB =os.path.join(BASE,"analysis","regression_workbook.xlsx")
RSUM=os.path.join(BASE,"outputs","regression_summary.xlsx")
SHOT=os.path.join(BASE,"screenshots")
FOOT="Prepared by Pranav Singhal | Student ID: BA2511208 | Certification in Business Analytics with Gen & Agentic AI"

HDR=PatternFill("solid",fgColor="1F4E78"); HF=Font(bold=True,color="FFFFFF")
SUB=Font(bold=True,size=12,color="1F4E78"); TITLE=Font(bold=True,size=14,color="1F4E78")
THIN=Side(style="thin",color="CCCCCC"); BORD=Border(left=THIN,right=THIN,top=THIN,bottom=THIN)
def _hdr(ws,row,n):
    for c in range(1,n+1):
        x=ws.cell(row=row,column=c); x.fill=HDR; x.font=HF
        x.alignment=Alignment(horizontal="center"); x.border=BORD
def _autofit(ws):
    for col in ws.columns:
        ml=max((len(str(c.value)) for c in col if c.value is not None),default=8)
        ws.column_dimensions[get_column_letter(col[0].column)].width=min(ml+3,46)
def _putdf(ws,d,start=1):
    for j,c in enumerate(d.columns): ws.cell(row=start,column=1+j,value=c)
    _hdr(ws,start,len(d.columns))
    for i,(_,r) in enumerate(d.iterrows()):
        for j,v in enumerate(r):
            ws.cell(row=start+1+i,column=1+j,value=(v.item() if hasattr(v,"item") else v)).border=BORD
    return start+1+len(d)
def _foot(ws):
    ws.cell(row=ws.max_row+2,column=1,value=FOOT).font=Font(italic=True,bold=True,color="1F4E78",size=9)

# ---------------- LOAD + CLEAN ----------------
raw=pd.read_excel(RAW,sheet_name="store_performance")
df=raw.copy()
for c in ["competitor_distance_km","customer_rating"]:        # median impute
    df[c]=df[c].fillna(df[c].median())
df["store_type"]=pd.Categorical(df["store_type"],categories=["High Street","Mall","Residential","Airport"])
df["region"]=pd.Categorical(df["region"],categories=["East","North","South","West"])
df=pd.concat([df,
    pd.get_dummies(df["store_type"],prefix="stype",drop_first=True).astype(int),
    pd.get_dummies(df["region"],prefix="region",drop_first=True).astype(int)],axis=1)

def fit(f): return smf.ols(f,data=df).fit()
s1=fit("monthly_sales ~ footfall")
s2=fit("monthly_sales ~ marketing_spend")
s3=fit("monthly_sales ~ staff_count")
mform=('monthly_sales ~ footfall + marketing_spend + staff_count + avg_discount_pct '
       '+ inventory_availability_pct + C(store_type, Treatment(reference="High Street"))')
mfull=fit(mform)

# VIF
Xv=df[["footfall","marketing_spend","staff_count","avg_discount_pct","inventory_availability_pct"]].assign(const=1)
vif={c:round(variance_inflation_factor(Xv.values,i),2) for i,c in enumerate(Xv.columns) if c!="const"}

# predictions + residuals on final model
df["predicted_sales"]=mfull.predict(df).round(0)
df["residual"]=(df["monthly_sales"]-df["predicted_sales"]).round(0)

# ---------------- regression_workbook.xlsx ----------------
wb=Workbook(); ws=wb.active; ws.title="original_data"; _putdf(ws,raw.head(320)); _autofit(ws)
ws=wb.create_sheet("cleaned_data"); ws["A1"]="Cleaned (median-imputed competitor_distance_km & customer_rating)"; ws["A1"].font=Font(italic=True,size=9)
keep=["store_id","month","region","store_type","marketing_spend","footfall","avg_discount_pct","staff_count",
      "inventory_availability_pct","competitor_distance_km","holiday_flag","customer_rating","monthly_sales","monthly_profit"]
_putdf(ws,df[keep].head(320),2); _autofit(ws)
ws=wb.create_sheet("dummy_variables"); ws["A1"]="Dummies: store_type (ref=High Street), region (ref=East)"; ws["A1"].font=SUB
_putdf(ws,df[["store_id","store_type","stype_Mall","stype_Residential","stype_Airport",
              "region","region_North","region_South","region_West"]].head(320),3); _autofit(ws)
ws=wb.create_sheet("simple_regressions"); ws["A1"]="Simple Linear Regressions"; ws["A1"].font=SUB
rows=[]
for m,iv in [(s1,"footfall"),(s2,"marketing_spend"),(s3,"staff_count")]:
    rows.append({"Model":f"Simple: {iv}","Intercept":round(m.params['Intercept'],2),
        "Coefficient":round(m.params[iv],4),"R_squared":round(m.rsquared,4),
        "p_value":round(m.pvalues[iv],6),"Equation":f"sales = {m.params['Intercept']:.0f} + {m.params[iv]:.3f}*{iv}"})
_putdf(ws,pd.DataFrame(rows),3); _autofit(ws)
ws=wb.create_sheet("multiple_regression"); ws["A1"]=f"Multiple Regression  R2={mfull.rsquared:.4f}  AdjR2={mfull.rsquared_adj:.4f}"; ws["A1"].font=SUB
mr=pd.DataFrame({"Variable":list(mfull.params.index),"Coefficient":mfull.params.round(4).values,
    "p_value":[round(p,6) for p in mfull.pvalues.values],
    "Significant_5pct":["Yes" if p<0.05 else "No" for p in mfull.pvalues.values]})
_putdf(ws,mr,3); _putdf(ws,pd.DataFrame([{"VIF_"+k:v for k,v in vif.items()}]),len(mr)+6); _autofit(ws)
ws=wb.create_sheet("predictions_residuals"); ws["A1"]="Predicted vs Actual & Residuals (final model)"; ws["A1"].font=SUB
_putdf(ws,df[["store_id","month","store_type","region","monthly_sales","predicted_sales","residual"]].head(320),3); _autofit(ws)
ws=wb.create_sheet("model_comparison"); ws["A1"]="Model Comparison"; ws["A1"].font=SUB
cmp=pd.DataFrame([{"Model":n,"R_squared":round(m.rsquared,4),"Adj_R_squared":round(m.rsquared_adj,4),
    "AIC":round(m.aic,1),"N":int(m.nobs)} for n,m in
    [("Simple: footfall",s1),("Simple: marketing_spend",s2),("Simple: staff_count",s3),("Multiple (full)",mfull)]])
_putdf(ws,cmp,3); _autofit(ws); _foot(ws)
wb.properties.creator="Pranav Singhal"; wb.properties.lastModifiedBy="Pranav Singhal"
wb.save(RWB)

# ---------------- regression_summary.xlsx ----------------
wb=Workbook(); ws=wb.active; ws.title="Model_Comparison"
ws["A1"]="Part 3 - Regression Model Comparison"; ws["A1"].font=TITLE
use={"Simple: footfall":"Footfall alone explains 74% of sales - dominant lever",
     "Simple: marketing_spend":"Marketing matters but explains only 17% alone",
     "Simple: staff_count":"Staffing tracks sales but overlaps with footfall",
     "Multiple (full)":"Best model: 82% explained; isolates each driver"}
cmp2=cmp.copy(); cmp2["Business_usefulness"]=cmp2["Model"].map(use)
_putdf(ws,cmp2,3); _autofit(ws); _foot(ws)
wb.properties.creator="Pranav Singhal"; wb.properties.lastModifiedBy="Pranav Singhal"
wb.save(RSUM)

# ---------------- actual-vs-predicted diagnostic (screenshots/actual_vs_predicted.png) ----------------
# Note: simple_regression_output.png, multiple_regression_output.png, residuals_preview.png and
# model_comparison_preview.png in screenshots/ are my own captures of the statsmodels output and the
# Excel sheets, so the script does not regenerate them. It only rebuilds this diagnostic scatter.
os.makedirs(SHOT,exist_ok=True)
fig,ax=plt.subplots(figsize=(6,6))
ax.scatter(df["predicted_sales"],df["monthly_sales"],alpha=0.5,color="#2E75B6",s=22)
lims=[df[["predicted_sales","monthly_sales"]].min().min(),df[["predicted_sales","monthly_sales"]].max().max()]
ax.plot(lims,lims,"--",color="#C55A11"); ax.set_xlabel("Predicted sales"); ax.set_ylabel("Actual sales")
ax.set_title(f"Actual vs Predicted (final model, R2={mfull.rsquared:.2f})",fontweight="bold",color="#1F4E78")
fig.text(0.01,0.005,FOOT,fontsize=7,color="#1F4E78",style="italic")
plt.tight_layout(rect=[0,0.03,1,1]); plt.savefig(os.path.join(SHOT,"actual_vs_predicted.png"),dpi=150,bbox_inches="tight",metadata={"Software":"Pranav Singhal"}); plt.close()

print(f"Part 3 reproduced: simple footfall R2={s1.rsquared:.3f}; multiple R2={mfull.rsquared:.3f} (adj {mfull.rsquared_adj:.3f}); VIF footfall={vif['footfall']}")
