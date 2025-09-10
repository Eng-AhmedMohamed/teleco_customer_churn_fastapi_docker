from pydantic import BaseModel, Field
from enum import Enum

class Gender(str, Enum):
    male = "Male"
    female = "Female"

class YesNo(str, Enum):
    yes = "Yes"
    no = "No"

class MultipleLines(str, Enum):
    no = "No"
    no_phone = "No phone service"
    yes = "Yes"

class InternetService(str, Enum):
    dsl = "DSL"
    fiber = "Fiber optic"
    no = "No"

class Contract(str, Enum):
    month = "Month-to-month"
    one_year = "One year"
    two_year = "Two year"

class PaymentMethod(str, Enum):
    bank = "Bank transfer (automatic)"
    credit = "Credit card (automatic)"
    electronic = "Electronic check"
    mailed = "Mailed check"

# ===== Pydantic Model =====
class CustomerData(BaseModel):
    gender: Gender
    SeniorCitizen: int = Field(ge=0, le=1)
    Partner: YesNo
    Dependents: YesNo
    tenure: int = Field(ge=0, le=72)
    PhoneService: YesNo
    MultipleLines: MultipleLines
    InternetService: InternetService
    OnlineSecurity: YesNo
    OnlineBackup: YesNo
    DeviceProtection: YesNo
    TechSupport: YesNo
    StreamingTV: YesNo
    StreamingMovies: YesNo
    Contract: Contract
    PaperlessBilling: YesNo
    PaymentMethod: PaymentMethod
    MonthlyCharges: float = Field(ge=0)
    TotalCharges: float = Field(ge=0)