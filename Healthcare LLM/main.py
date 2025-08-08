from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Dummy prediction function.
# Replace this with your actual hazard/product category prediction logic.
def dummy_predict(incident_text: str):
    # Use some simple conditional logic as a placeholder.
    hazard=['biological', 'foreign bodies', 'chemical', 'fraud',
       'organoleptic aspects', 'allergens', 'packaging defect',
       'other hazard', 'food additives and flavourings', 'migration']
    for i in hazard: 
        if i in incident_text.lower():
            hazard_type= i
        else: 
            hazard_type="Unknown"
    product=['meat, egg and dairy products', 'prepared dishes and snacks',
       'cereals and bakery products', 'confectionery',
       'ices and desserts', 'alcoholic beverages',
       'fruits and vegetables', 'other food product / mixed',
       'cocoa and cocoa preparations, coffee and tea',
       'nuts, nut products and seeds', 'seafood',
       'soups, broths, sauces and condiments', 'fats and oils',
       'non-alcoholic beverages', 'food contact materials',
       'dietetic foods, food supplements, fortified foods',
       'herbs and spices', 'food additives and flavourings',
       'sugars and syrups', 'honey and royal jelly', 'feed materials',
       'pet feed']
    for j in product: 
        if j in incident_text.lower():
            product_category= j
        else: 
            product_category="Unknown"
    return hazard_type, product_category

# Web interface: Render the HTML form.
@app.get("/")
async def read_form(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "hazard_type": None, "product_category": None})

# Web interface: Process form submission and display predictions.
@app.post("/predict", response_class=HTMLResponse)
async def predict_incident(request: Request, incident_text: str = Form(...)):
    hazard_type, product_category = dummy_predict(incident_text)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "incident_text": incident_text,
        "hazard_type": hazard_type,
        "product_category": product_category
    })

# RESTful API endpoint for programmatic access.
class IncidentReport(BaseModel):
    incident_text: str

@app.post("/api/predict")
async def api_predict(report: IncidentReport):
    hazard_type, product_category = dummy_predict(report.incident_text)
    return {"hazard_type": hazard_type, "product_category": product_category}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)