from http.client import HTTPException

import uvicorn
from fastapi import FastAPI, HTTPException, Body
from db import database, db_methods
from sqlalchemy import Table

from utilities.api_models import Detective

app = FastAPI()
detectives_table = Table('Detective', database.metadata_obj, autoload_with=database.engine)
locations_table = Table('Location', database.metadata_obj, autoload_with=database.engine)


@app.get('/detectives')
async def get_detectives():
    res = db_methods.get_detectives(detectives_table)
    return res, 200


@app.get('/locations')
async def get_locations():
    res = db_methods.get_locations(locations_table)
    return res, 200


@app.post('/new_detective')
async def create_detective(data: Detective):
    try:
        db_methods.insert_detective(detectives_table, data.name, data.clue_count, data.location_id)
        return {'detective name': data.name, 'clue count': data.clue_count}, 200
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete('/delete_detective')
async def delete_detective(data: Detective):
    try:
        db_methods.delete_detective(detectives_table, data.name)
        return {'message': f'Детектив {data.name} успешно удалён'}, 200
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


if __name__ == '__main__':
    uvicorn.run('api:app', reload=True)
