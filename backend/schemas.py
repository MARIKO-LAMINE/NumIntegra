from pydantic import BaseModel, field_validator
from typing import List


class IntegrateRequest(BaseModel):
    function: str
    a: float
    b: float
    n: int = 100
    methods: List[str]

    @field_validator("b")
    @classmethod
    def b_greater_than_a(cls, b, info):
        if "a" in info.data and b <= info.data["a"]:
            raise ValueError("b doit etre strictement superieur a a")
        return b

    @field_validator("n")
    @classmethod
    def n_in_range(cls, n):
        if not (2 <= n <= 10000):
            raise ValueError("n doit etre entre 2 et 10000")
        return n

    @field_validator("methods")
    @classmethod
    def methods_not_empty(cls, methods):
        allowed = {
            "rectangle_gauche", "rectangle_droit", "milieu",
            "trapeze", "simpson", "simpson38", "gauss"
        }
        for m in methods:
            if m not in allowed:
                raise ValueError(f"Methode inconnue : {m}")
        if not methods:
            raise ValueError("Au moins une methode est requise")
        return methods


class DerivationRequest(BaseModel):
    function: str
    x0: float
    h: float = 0.001
    methods: List[str]

    @field_validator("h")
    @classmethod
    def h_positive(cls, h):
        if h <= 0:
            raise ValueError("Le pas h doit etre strictement positif")
        return h

    @field_validator("methods")
    @classmethod
    def methods_not_empty(cls, methods):
        allowed = {"forward", "backward", "central", "order2"}
        for m in methods:
            if m not in allowed:
                raise ValueError(f"Methode inconnue : {m}")
        if not methods:
            raise ValueError("Au moins une methode est requise")
        return methods


class MethodResult(BaseModel):
    value: float
    error_abs: float
    error_rel: float | None = None
    time_ms: float


class IntegrateResponse(BaseModel):
    latex: str
    exact: float | None
    results: dict[str, MethodResult]
    plot_x: list[float]
    plot_y: list[float]


class DerivationMethodResult(BaseModel):
    value: float
    error_abs: float


class DerivationResponse(BaseModel):
    latex: str
    exact: float | None
    results: dict[str, DerivationMethodResult]
    plot_x: list[float]
    plot_y: list[float]
    plot_dy_exact: list[float] | None


class ExampleItem(BaseModel):
    label: str
    function: str
    a: float
    b: float
    x0: float
