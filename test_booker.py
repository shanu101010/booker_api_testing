import pytest
import requests

URL = "https://restful-booker.herokuapp.com/booking"
HEADERS = {"Accept": "application/json"}

def make_booking(name, price, checkin, checkout):
    return {"firstname": name, "lastname": "User", "totalprice": price,
            "depositpaid": True,
            "bookingdates": {"checkin": checkin, "checkout": checkout}}

def test_saved_data_matches():
    sent = make_booking("Test", 500, "2027-01-10", "2027-01-12")
    created = requests.post(URL, json=sent, headers=HEADERS, timeout=30)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]
    saved = requests.get(f"{URL}/{booking_id}", headers=HEADERS, timeout=30)
    assert saved.json() == sent

@pytest.mark.parametrize("name,price,checkin,checkout", [
    ("", 500, "2027-01-10", "2027-01-12"),
    ("Test", -500, "2027-01-10", "2027-01-12"),
    ("Test", 500, "2027-01-12", "2027-01-10"),
], ids=["empty_name", "negative_price", "checkout_before_checkin"])
def test_bad_booking_is_rejected(name, price, checkin, checkout):
    bad = make_booking(name, price, checkin, checkout)
    response = requests.post(URL, json=bad, headers=HEADERS, timeout=30)
    assert response.status_code != 200, "Bad booking was accepted"

def test_change_and_cancel_booking():
    booking = make_booking("Test", 500, "2027-01-10", "2027-01-12")
    created = requests.post(URL, json=booking, headers=HEADERS, timeout=30)
    link = f"{URL}/{created.json()['bookingid']}"

    login = requests.post("https://restful-booker.herokuapp.com/auth",
                          json={"username": "admin", "password": "password123"},
                          timeout=30)
    headers = {**HEADERS, "Cookie": f"token={login.json()['token']}"}

    booking["totalprice"] = 700
    requests.put(link, json=booking, headers=headers, timeout=30)
    assert requests.get(link, headers=HEADERS, timeout=30).json() == booking

    requests.delete(link, headers=headers, timeout=30)
    assert requests.get(link, headers=HEADERS, timeout=30).status_code == 404
