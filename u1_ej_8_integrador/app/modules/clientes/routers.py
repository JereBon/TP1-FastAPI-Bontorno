from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List, Optional
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])


# ---------------------------------------------------------
# ALTA DE CLIENTE
# Método: POST | Endpoint: /clientes | Estado: 201 Created
# ---------------------------------------------------------
@router.post(
    "/", response_model=schemas.ClienteRead, status_code=status.HTTP_201_CREATED
)
def alta_cliente(cliente: schemas.ClienteCreate):
    return services.crear(cliente)


# ---------------------------------------------------------
# LISTAR CLIENTES CON FILTRO Y PAGINACIÓN
# Método: GET | Endpoint: /clientes | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/", response_model=List[schemas.ClienteRead], status_code=status.HTTP_200_OK
)
def listar_clientes(
    skip: int = Query(0, ge=0, description="Registros a saltar"),
    limit: int = Query(10, le=50, description="Límite por página"),
    tipo_cliente: Optional[str] = Query(None, description="Filtrar por VIP, Regular o Mayorista")
):
    return services.obtener_todos(skip, limit, tipo_cliente)


# ---------------------------------------------------------
# DETALLE DE CLIENTE
# Método: GET | Endpoint: /clientes/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
def detalle_cliente(id: int = Path(..., gt=0)):
    cliente = services.obtener_por_id(id)
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return cliente


# ---------------------------------------------------------
# ACTUALIZACIÓN TOTAL DE CLIENTE
# Método: PUT | Endpoint: /clientes/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
def actualizar_cliente(cliente: schemas.ClienteCreate, id: int = Path(..., gt=0)):
    actualizado = services.actualizar_total(id, cliente)
    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return actualizado


# ---------------------------------------------------------
# BORRADO LÓGICO
# Método: PUT | Endpoint: /clientes/{id}/desactivar | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}/desactivar",
    response_model=schemas.ClienteRead,
    status_code=status.HTTP_200_OK,
)
def desactivar_cliente(id: int = Path(..., gt=0)):
    desactivado = services.desactivar(id)
    if not desactivado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return desactivado


# ---------------------------------------------------------
# BENEFICIOS DEL CLIENTE (Lógica de Negocio)
# Método: GET | Endpoint: /clientes/{id}/beneficios | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}/beneficios",
    response_model=schemas.BeneficiosResponse,
    status_code=status.HTTP_200_OK,
)
def consultar_beneficios(id: int = Path(..., gt=0)):
    resultado = services.obtener_beneficios(id)
    if not resultado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado"
        )
    return resultado
