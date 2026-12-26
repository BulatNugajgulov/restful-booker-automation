from pydantic import BaseModel


class BookingDates(BaseModel):
    checkin: str
    checkout: str


class BookingDetails(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None


class CreatedBookingResponse(BaseModel):
    bookingid: int
    booking: BookingDetails

