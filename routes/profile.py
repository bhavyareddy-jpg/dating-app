from fastapi import APIRouter
from schemas.profile import EditProfile, ProfileImageSelect

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)

@router.get("/")
def get_profile():
    return {
        "message": "Profile fetched successfully"
    }
@router.get("/images")
def get_profile_images():
    return {
        "message": "Profile images fetched"
    }

@router.post("/select-image")
def select_image(data: ProfileImageSelect):
    return {
        "message": "Profile image selected",
        "selected_image_id": data.image_id
    }

@router.get("/selected-image")
def get_selected_image():
    return {
        "message": "Selected image"
    }
@router.put("/edit")
def edit_profile(data: EditProfile):
    return {
        
        "data": data,
        "message": "Profile updated successfully"
    }
