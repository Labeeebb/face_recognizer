from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.leave import LeaveRequest, LeaveResponse
from app.services.leave_service import LeaveService

router = APIRouter()
leave_service = LeaveService()

@router.post("/", response_model=LeaveResponse)
async def create_leave_request(leave_request: LeaveRequest):
    try:
        return await leave_service.create_leave_request(leave_request)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[LeaveResponse])
async def get_leave_requests():
    try:
        return await leave_service.get_leave_requests()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{leave_id}", response_model=LeaveResponse)
async def get_leave_request(leave_id: int):
    try:
        return await leave_service.get_leave_request(leave_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{leave_id}", response_model=LeaveResponse)
async def update_leave_request(leave_id: int, leave_request: LeaveRequest):
    try:
        return await leave_service.update_leave_request(leave_id, leave_request)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{leave_id}")
async def delete_leave_request(leave_id: int):
    try:
        await leave_service.delete_leave_request(leave_id)
        return {"detail": "Leave request deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))