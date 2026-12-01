from sqlmodel import Session, select
from sqlalchemy.exc import SQLAlchemyError
from schema.spectra_models import Galaxy, GalaxySpectrum, ReferenceLine
from schema.database import engine


def get_all_galaxies():
    try:
        with Session(engine) as session:
            return session.exec(select(Galaxy)).all()
    except SQLAlchemyError as e:
        return {"error": f"Database error: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected failure: {str(e)}"}


def get_galaxy_spectrum(galaxy_id: str):
    try:
        with Session(engine) as session:
            galaxy = session.exec(select(Galaxy).where(Galaxy.galaxy_id == galaxy_id)).first()
            if galaxy is None:
                return None
            return session.exec(select(GalaxySpectrum).where(GalaxySpectrum.galaxy_pk == galaxy.pk)).all()
    except SQLAlchemyError as e:
        return {"error": f"Database error: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected failure: {str(e)}"}


def get_all_reference_lines():
    try:
        with Session(engine) as session:
            return session.exec(select(ReferenceLine)).all()
    except SQLAlchemyError as e:
        return {"error": f"Database error: {str(e)}"}
    except Exception as e:
        return {"error": f"Unexpected failure: {str(e)}"}