from fastapi import APIRouter

router = APIRouter()

EMERGENCY_HOSPITALS = [
    {
        "name": "Apollo Hospital",
        "city": "Hyderabad",
        "specialty": "Emergency"
    },
    {
        "name": "Yashoda Hospital",
        "city": "Hyderabad",
        "specialty": "Cardiology"
    },
    {
        "name": "CARE Hospitals",
        "city": "Hyderabad",
        "specialty": "Trauma"
    }
]


@router.get("/recommend-hospitals")
def recommend_hospitals(city: str = "Hyderabad"):

    hospitals = [
        h for h in EMERGENCY_HOSPITALS
        if h["city"].lower() == city.lower()
    ]

    return {
        "recommended_hospitals": hospitals
    }