from fastapi import FastAPI , HTTPException , Path , Query 
from fastapi.responses import JSONResponse
from pydantic import BaseModel , Field , computed_field
from typing import List , Dict , Annotated ,Literal
import json 

class Patient(BaseModel):
    id:str
    name:Annotated[str , Field(max_length=100 , description='Name of the patient')]
    age:Annotated[int , Field(gt=0 , lt=100, description='age of the patient')]
    gender:Annotated[Literal['male' , 'female' , 'others'] , Field(description='CHOOSE ONE')]
    city:Annotated[str , Field(description='Name of the city you born')]
    weight:Annotated[float , Field(gt=0 , description='weight of the patient')]
    height:Annotated[float , Field(gt=0 , description='height of the patient')]

    @computed_field()
    @property
    def bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi < 18.5:
            return 'underweight'
        elif self.bmi > 25:
            return 'overweight'
        else:
            return 'healthy'
        

    
app = FastAPI()

# def load_data():
#     with open('patient.json' , 'r') as f:
#         data = json.load(f)
#     return data

def load_data():
    try:
        with open('patient.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}

def save_data(data):
    with open('patient.json' , 'w') as f:
        json.dump(data , f)


@app.get('/')
def home():
    return {"message": "patient management system"}

@app.get('/about')
def about():
    return {'messages' : 'a fully functional API to manage patient record'}

@app.get('/view')
def view():
    data = load_data()
    return {"total": len(data), "patients": [{"id": pid, **info} for pid, info in data.items()]}


@app.get('/patients')
def list_patients():
    data = load_data()
    return [{"id": pid, **info} for pid, info in data.items()]


@app.get('/patient/{patient_id}')
def view_patient(patient_id:str = Path(..., description="ID of the database" , example="P001")):
    data = load_data()

    if patient_id in data:
        return {"id": patient_id, **data[patient_id]}
    raise HTTPException(status_code=404 , detail="patient not found")

@app.get('/sort')
def sorting_data(sort_by:str=Query(...,  description='sort on the basis of height , weight or bmi'), order:str=Query('asc' , description='sort on the basis of ascending or descending order')):
    valid_field = ['height' , 'weight' , 'bmi']

    if sort_by not in valid_field:
        raise HTTPException(status_code=404 , detail=f'invalid field select from {valid_field}') 

    if order not in ['asc' , 'desc']:
        raise HTTPException(status_code=400 , detail='Invalid order select between asc and desc')
    
    data = load_data()

    sort_order = True if order=='desc' else False

    sorted_data = sorted(data.values() , key=lambda x:x.get(sort_by , 0) , reverse=sort_order)

    return sorted_data

@app.post('/create')
def create_patient(patient:Patient):

    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400 , detail="patient already exists")
    
    data[patient.id] = patient.model_dump(exclude=['id'])
    save_data(data)

    return JSONResponse(status_code=201 , content='patient created sucessfully')






