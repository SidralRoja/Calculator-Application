from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel


app = FastAPI(
    title="Calculator Application",
    description="A simple calculator application built using FastAPI",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")


# Store calculation history temporarily
calculation_history = []


class CalculationRequest(BaseModel):
    number1: float
    number2: float
    operation: str


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "calculator-app"
    }


@app.post("/calculate")
def calculate(data: CalculationRequest):

    number1 = data.number1
    number2 = data.number2
    operation = data.operation.lower()

    if operation == "add":
        result = number1 + number2
        symbol = "+"

    elif operation == "subtract":
        result = number1 - number2
        symbol = "-"

    elif operation == "multiply":
        result = number1 * number2
        symbol = "×"

    elif operation == "divide":

        if number2 == 0:
            raise HTTPException(
                status_code=400,
                detail="Cannot divide by zero"
            )

        result = number1 / number2
        symbol = "÷"

    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid operation"
        )

    calculation = {
        "number1": number1,
        "number2": number2,
        "operation": operation,
        "expression": f"{number1} {symbol} {number2}",
        "result": result
    }

    calculation_history.append(calculation)

    return calculation


@app.get("/history")
def get_history():
    return {
        "history": calculation_history
    }


@app.delete("/history")
def clear_history():

    calculation_history.clear()

    return {
        "message": "Calculation history cleared"
    }