def test_user_name(user_data):
    assert user_data["name"] == "Anastasiia"


def test_user_role(user_data):
    assert user_data["role"] == "QA"


def test_user_age(user_data):
    assert user_data["age"] == 26

def test_resource(test_resource):
    print("Running test")
    assert True

def test_admin_permissions(admin_permissions):
    assert admin_permissions["user"]["name"] == "Admin"
    assert admin_permissions["user"]["role"] == "administrator"

    assert "read" in admin_permissions["permissions"]
    assert "write" in admin_permissions["permissions"]
    assert "delete" in admin_permissions["permissions"]