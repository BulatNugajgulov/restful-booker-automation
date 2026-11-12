from pydantic import BaseModel


class CreatedBookingResponse(BaseModel):
    bookingid: int
    booking: dict
