from fastapi import APIRouter, HTTPException
from app.schemas.geofence import GeofenceCreate, GeofenceUpdate, Geofence
from app.services.geolocation_service import GeofenceService

router = APIRouter()
geofence_service = GeofenceService()

@router.post("/", response_model=Geofence)
async def create_geofence(geofence: GeofenceCreate):
    return await geofence_service.create_geofence(geofence)

@router.get("/{geofence_id}", response_model=Geofence)
async def read_geofence(geofence_id: int):
    geofence = await geofence_service.get_geofence(geofence_id)
    if not geofence:
        raise HTTPException(status_code=404, detail="Geofence not found")
    return geofence

@router.put("/{geofence_id}", response_model=Geofence)
async def update_geofence(geofence_id: int, geofence: GeofenceUpdate):
    updated_geofence = await geofence_service.update_geofence(geofence_id, geofence)
    if not updated_geofence:
        raise HTTPException(status_code=404, detail="Geofence not found")
    return updated_geofence

@router.delete("/{geofence_id}", response_model=dict)
async def delete_geofence(geofence_id: int):
    success = await geofence_service.delete_geofence(geofence_id)
    if not success:
        raise HTTPException(status_code=404, detail="Geofence not found")
    return {"message": "Geofence deleted successfully"}