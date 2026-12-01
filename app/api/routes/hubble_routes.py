from fastapi import APIRouter, HTTPException
from app.services.hubble_db_service import *

router = APIRouter()


@router.get("/galaxies")
def api_get_all_galaxies():
    galaxies = get_all_galaxies()
    return galaxies


@router.get("/galaxies/{galaxy_id}/spectrum")
def api_get_galaxy_spectrum(galaxy_id: str):
    spectrum = get_galaxy_spectrum(galaxy_id)
    if spectrum is None:
        raise HTTPException(
            status_code=404, detail=f"Galaxy not found for {galaxy_id}")
    return spectrum


@router.get("/reference-lines")
def api_get_all_reference_lines():
    reference_lines = get_all_reference_lines()
    return reference_lines