from fastapi import APIRouter
from sqlalchemy import create_engine, text
from geopy.distance import geodesic

router = APIRouter()

DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/medical_platform"

engine = create_engine(DATABASE_URL)


# --------------------------------------------------------
# COMMON RESPONSE HELPERS
# --------------------------------------------------------

def success_response(data):
    return {
        "success": True,
        "count": len(data),
        "data": data
    }


def error_response(message, details=None):
    response = {
        "success": False,
        "message": message
    }

    if details:
        response["details"] = str(details)

    return response


# --------------------------------------------------------
# COMMON HOSPITAL FORMATTER
# --------------------------------------------------------

def format_hospital(row, extra_data=None):

    hospital = {
        "id": row.id,
        "hospital_name": row.hospital_name or "Unknown Hospital",
        "city": row.city or "Unknown City",
        "state": row.state or "Unknown State",
        "specialty": row.specialty or "General",
        "emergency_available": row.emergency_available,
        "latitude": row.latitude,
        "longitude": row.longitude
    }

    if extra_data:
        hospital.update(extra_data)

    return hospital


# --------------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------------

def get_connection():

    try:
        return engine.connect()

    except Exception as e:
        raise Exception(f"Database connection failed: {e}")


# --------------------------------------------------------
# HOME API
# --------------------------------------------------------

@router.get("/")
def home():

    return {
        "message": "Medical Emergency Platform Running",
        "status": "healthy"
    }


# --------------------------------------------------------
# GET ALL HOSPITALS
# --------------------------------------------------------

@router.get("/hospitals")
def get_hospitals():

    try:

        connection = get_connection()

        query = text("SELECT * FROM hospitals")

        result = connection.execute(query)

        hospitals = []

        seen_ids = set()

        for row in result:

            if row.id in seen_ids:
                continue

            seen_ids.add(row.id)

            hospitals.append(format_hospital(row))

        connection.close()

        if not hospitals:
            return error_response("No hospitals found")

        return success_response(hospitals)

    except Exception as e:

        return error_response(
            "Failed to fetch hospitals",
            e
        )


# --------------------------------------------------------
# SEARCH BY SPECIALTY
# --------------------------------------------------------

@router.get("/hospitals/{specialty}")
def get_hospitals_by_specialty(specialty: str):

    try:

        specialty = specialty.strip()

        if not specialty:
            return error_response(
                "Specialty cannot be empty"
            )

        if len(specialty) > 100:
            return error_response(
                "Specialty name too long"
            )

        connection = get_connection()

        query = text("""
            SELECT * FROM hospitals
            WHERE LOWER(specialty) = LOWER(:specialty)
        """)

        result = connection.execute(
            query,
            {"specialty": specialty}
        )

        hospitals = [
            format_hospital(row)
            for row in result
        ]

        connection.close()

        if not hospitals:
            return error_response(
                f"No hospitals found for specialty '{specialty}'"
            )

        return success_response(hospitals)

    except Exception as e:

        return error_response(
            "Failed to fetch specialty hospitals",
            e
        )


# --------------------------------------------------------
# SEARCH BY CITY
# --------------------------------------------------------

@router.get("/city/{city}")
def get_hospitals_by_city(city: str):

    try:

        city = city.strip()

        if not city:
            return error_response(
                "City cannot be empty"
            )

        if len(city) > 100:
            return error_response(
                "City name too long"
            )

        connection = get_connection()

        query = text("""
            SELECT * FROM hospitals
            WHERE LOWER(city) = LOWER(:city)
        """)

        result = connection.execute(
            query,
            {"city": city}
        )

        hospitals = [
            format_hospital(row)
            for row in result
        ]

        connection.close()

        if not hospitals:
            return error_response(
                f"No hospitals found in '{city}'"
            )

        return success_response(hospitals)

    except Exception as e:

        return error_response(
            "Failed to fetch city hospitals",
            e
        )


# --------------------------------------------------------
# EMERGENCY HOSPITALS
# --------------------------------------------------------

@router.get("/emergency")
def get_emergency_hospitals():

    try:

        connection = get_connection()

        query = text("""
            SELECT * FROM hospitals
            WHERE emergency_available = true
        """)

        result = connection.execute(query)

        hospitals = []

        for row in result:

            if row.latitude is None:
                continue

            if row.longitude is None:
                continue

            if row.latitude < -90 or row.latitude > 90:
                continue

            if row.longitude < -180 or row.longitude > 180:
                continue

            hospitals.append(format_hospital(row))

        connection.close()

        if not hospitals:
            return error_response(
                "No emergency hospitals found"
            )

        return success_response(hospitals)

    except Exception as e:

        return error_response(
            "Failed to fetch emergency hospitals",
            e
        )


# --------------------------------------------------------
# NON-EMERGENCY HOSPITALS
# --------------------------------------------------------

@router.get("/non-emergency")
def get_non_emergency_hospitals():

    try:

        connection = get_connection()

        query = text("""
            SELECT * FROM hospitals
            WHERE emergency_available = false
        """)

        result = connection.execute(query)

        hospitals = []

        for row in result:

            hospitals.append(
                format_hospital(
                    row,
                    {
                        "message": "Emergency services unavailable"
                    }
                )
            )

        connection.close()

        if not hospitals:
            return error_response(
                "All hospitals support emergency services"
            )

        return success_response(hospitals)

    except Exception as e:

        return error_response(
            "Failed to fetch non-emergency hospitals",
            e
        )


@router.get("/nearby")
def get_nearby_hospitals(
        latitude: float,
        longitude: float,
        radius_km: float = 100
):

    try:

        if latitude < -90 or latitude > 90:
            return {
                "success": False,
                "message": "Invalid latitude value"
            }

        if longitude < -180 or longitude > 180:
            return {
                "success": False,
                "message": "Invalid longitude value"
            }

        connection = get_connection()

        query = text("SELECT * FROM hospitals")

        result = connection.execute(query)

        user_location = (latitude, longitude)

        nearby_hospitals = []

        for row in result:

            hospital_location = (
                row.latitude,
                row.longitude
            )

            distance = geodesic(
                user_location,
                hospital_location
            ).kilometers

            # IMPORTANT FILTER
            if distance <= radius_km:

                nearby_hospitals.append({

                    "id": row.id,
                    "hospital_name": row.hospital_name,
                    "city": row.city,
                    "state": row.state,
                    "specialty": row.specialty,
                    "emergency_available": row.emergency_available,
                    "latitude": row.latitude,
                    "longitude": row.longitude,
                    "distance_km": round(distance, 2)
                })

        connection.close()

        nearby_hospitals.sort(
            key=lambda x: x["distance_km"]
        )

        if len(nearby_hospitals) == 0:

            return {
                "success": False,
                "message": f"No hospitals found within {radius_km} km"
            }

        return {
            "success": True,
            "radius_km": radius_km,
            "user_location": {
                "latitude": latitude,
                "longitude": longitude
            },
            "nearest_hospitals": nearby_hospitals
        }

    except Exception as e:

        return {
            "success": False,
            "message": str(e)
        }


# --------------------------------------------------------
# NEARBY EMERGENCY + SPECIALTY HOSPITALS
# --------------------------------------------------------

@router.get("/nearby-emergency-specialty")
def get_nearby_emergency_specialty_hospitals(
        latitude: float,
        longitude: float,
        specialty: str,
        radius_km: float = 100
):

    try:

        # Latitude validation
        if latitude < -90 or latitude > 90:
            return error_response(
                "Invalid latitude value"
            )

        # Longitude validation
        if longitude < -180 or longitude > 180:
            return error_response(
                "Invalid longitude value"
            )

        # Empty specialty validation
        if specialty.strip() == "":
            return error_response(
                "Specialty cannot be empty"
            )

        connection = get_connection()

        query = text("""
            SELECT * FROM hospitals
            WHERE emergency_available = true
            AND LOWER(specialty) = LOWER(:specialty)
        """)

        result = connection.execute(
            query,
            {"specialty": specialty}
        )

        user_location = (latitude, longitude)

        nearby_hospitals = []

        for row in result:

            if row.latitude is None:
                continue

            if row.longitude is None:
                continue

            hospital_location = (
                row.latitude,
                row.longitude
            )

            distance = geodesic(
                user_location,
                hospital_location
            ).kilometers

            # Radius filtering
            if distance <= radius_km:

                nearby_hospitals.append(

                    format_hospital(
                        row,
                        {
                            "distance_km": round(distance, 2),
                            "priority": "HIGH"
                        }
                    )
                )

        connection.close()

        nearby_hospitals.sort(
            key=lambda x: x["distance_km"]
        )

        if len(nearby_hospitals) == 0:

            return {
                "success": False,
                "message": f"No nearby emergency hospitals found for specialty '{specialty}' within {radius_km} km"
            }

        return {
            "success": True,
            "specialty": specialty,
            "radius_km": radius_km,
            "user_location": {
                "latitude": latitude,
                "longitude": longitude
            },
            "nearest_emergency_specialty_hospitals": nearby_hospitals
        }

    except Exception as e:

        return error_response(
            "Failed to fetch nearby emergency specialty hospitals",
            e
        )

