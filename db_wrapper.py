import logging
import config

def connect():
    """Return a connected fdb connection using values from config.

    This function imports fdb only when called so the module import
    doesn't fail at top-level if fdb is not installed.
    """
    if config.DEV_MODE:
        raise RuntimeError("DEV_MODE is enabled - no real DB connection")

    try:
        import fdb
    except Exception as e:
        logging.exception("Failed to import fdb library")
        raise

    try:
        con = fdb.connect(dsn=str(config.DB), user=str(config.DB_USER), password=str(config.DB_PASSWORD), fb_library_name=str(config.FBCLIENT))
        return con
    except Exception:
        logging.exception("Failed to connect to Firebird database at %s", config.DB)
        raise
