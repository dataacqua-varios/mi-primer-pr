def saludar(nombre: str) -> str:
    """Devuelve un saludo personalizado para la persona indicada."""
    if not nombre:
        return "¡Hola!"
    return f"¡Hola, {nombre}!"


if __name__ == "__main__":
    print(saludar("mundo"))
