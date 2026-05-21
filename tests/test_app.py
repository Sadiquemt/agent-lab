from src.app import verify_user_status

def test_verification_logic():
    assert verify_user_status(1) == True
