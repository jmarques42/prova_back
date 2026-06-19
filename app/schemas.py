from pydantic import BaseModel, Field, validator
from typing import Optional

class ProdutoBase(BaseModel):
    nome: str = Field(..., min_length=1)
    preco: float = Field(..., gt=0)
    estoque: Optional[int] = 0
    ativo: Optional[bool] = True

    @validator('nome')
    def nome_nao_vazio(cls, v):
        if not v.strip():
            raise ValueError('O nome não pode ser vazio ou apenas espaços')
        return v

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoResponse(ProdutoBase):
    id: int

    class Config:
        from_attributes = True
