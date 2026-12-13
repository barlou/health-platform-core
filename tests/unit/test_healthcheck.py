from health_platform_core.healthcheck import healthcheck 

def test_healthcheck_identifies_package():
    result = healthcheck()
    assert result["status"] == "ok"
    assert result["component"] == "health-platform-core"