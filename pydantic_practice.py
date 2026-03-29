from pydantic import BaseModel , Field
from typing import List , Dict , Annotated , Optional

class patient(BaseModel):
    name: Annotated[str , Field(max_length=50 , title='name of the patient')]
    age:Annotated[int  , Field(gt=0 , lt=30 , )]
    weight:Annotated[int , Field(lt=60)]
    allergies:Annotated[Optional[List[str]] , Field(max_length=5)] = None
    contact_details:Dict[str , str]


def insert_patient_data(patient:patient):
    print(patient.name)
    print(patient.age)
    print(patient.contact_details)
    print(patient.allergies)

patient_info = {'name':'Jatin' , 'age':22 , 'weight':45 , 'allergies':['feaver', 'cold'] , 'contact_details':{'emai':'jatin@gmail.com'}} 

patient1= patient(**patient_info)

insert_patient_data(patient1)