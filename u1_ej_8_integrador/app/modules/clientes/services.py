from typing import List, Optional
from .schemas import ClienteCreate, ClienteRead, BeneficiosResponse

# Simulamos que la BD guarda objetos tipo ClienteRead (con ID asignado)
db_clientes: List[ClienteRead] = []
id_counter = 1


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def obtener_todos(skip: int, limit: int, tipo_cliente: Optional[str] = None) -> List[ClienteRead]:
    # Primero aplicamos el filtro avanzado si existe
    resultados = db_clientes
    if tipo_cliente:
        resultados = [c for c in resultados if c.tipo_cliente == tipo_cliente]
    
    # Luego paginación
    return resultados[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None


def actualizar_total(id: int, data: ClienteCreate) -> Optional[ClienteRead]:
    # Reemplazo total: Requiere todos los campos validables (ClienteCreate)
    for index, c in enumerate(db_clientes):
        if c.id == id:
            cliente_actualizado = ClienteRead(id=id, **data.model_dump())
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None


def desactivar(id: int) -> Optional[ClienteRead]:
    # Borrado lógico: Solo altera el estado 'activo' a False
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            cliente_actualizado = ClienteRead(**c_dict)
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None


def obtener_beneficios(id: int) -> Optional[BeneficiosResponse]:
    cliente = obtener_por_id(id)
    if not cliente:
        return None

    # Lógica de negocio (Business rules) dependientes del tipo de cliente
    descuento = 0.0
    envio = False
    prioridad = False

    if cliente.tipo_cliente == "VIP":
        descuento = 20.0
        envio = True
        prioridad = True
    elif cliente.tipo_cliente == "Mayorista":
        descuento = 15.0
        envio = True
        prioridad = False
    elif cliente.tipo_cliente == "Regular":
        descuento = 5.0
        envio = False
        prioridad = False

    # Bonus extra: si gastaron más de 10k, tienen un 5% de descuento adicional
    if cliente.gasto_total > 10000:
        descuento += 5.0

    return BeneficiosResponse(
        descuento_porcentaje=descuento,
        envio_gratis=envio,
        atencion_prioritaria=prioridad
    )
