import json

from fastapi import FastAPI, Path , HTTPException , Query

app = FastAPI()

def load_data():
    with open(r"C:\Users\jatin\OneDrive\Documents\Fast_api\myvenv\patient.json") as f:
        data = json.load(f)
        return data

@app.get('/')
def home():
    return {"message": "patient management system"}

@app.get('/about')
def about():
    return {'messages' : 'a fully functional API to manage patient record'}

@app.get('/view')
def view(): 
    data = load_data()

    return data



@app.get('/patient/{patient_id}')
def view_patient(patient_id:str = Path(..., description="ID of the database" , example="P001")):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404 , detail="patient not found")

@app.get('/sort')
def sorting_data(sort_by:str=Query(...,  description='sort on the basis of height , weight or bmi'), order:str=Query('asc' , description='sort on the basis of ascending or descending order')):
    valid_feild = ['height' , 'weight' , 'bmi']

    if sort_by not in valid_feild:
        raise HTTPException(status_code=404 , detail='invalid feild select from {valid_feild}') 

    if order not in ['asc' , 'desc']:
        raise HTTPException(status_code=400 , detail='Invalid order select between acs and desc')
    
    data = load_data()

    sort_order = True if order=='desc' else False

    sorted_data = sorted(data.values() , key=lambda x:x.get(sort_by , 0) , reverse=sort_order)

    return sorted_data


