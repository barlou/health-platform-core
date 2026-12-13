from health_platform_core import __version__

def healthcheck() -> dict[str, str]:
    return {"status": "ok", "component": "health-platform-core", "version": __version__}