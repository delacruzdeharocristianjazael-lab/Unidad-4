class UnderageRegistrationError(Exception):
    # Excepción lanzada cuando el valor está por debajo del límite mínimo
    def __init__(self, years, min_age=18):
        self.years = years
        self.min_age = min_age
        super().__init__(f"La edad {years} no alcanza el mínimo requerido de {min_age}.")


class ExceededAgeLimitError(Exception):
    # Excepción lanzada cuando el valor supera el tope permitido
    def __init__(self, years, max_age=120):
        self.years = years
        self.max_age = max_age
        super().__init__(f"La edad {years} supera el límite máximo de {max_age}.")


def validate_user_age(years):
    # Evalúa si la edad cae fuera del rango aceptado
    if years < 18:
        raise UnderageRegistrationError(years)
    if years > 120:
        raise ExceededAgeLimitError(years)
    print("Registro aprobado: edad dentro del rango válido.")


def main():
    try:
        user_input = int(input("Ingresa la edad del usuario: "))
        validate_user_age(user_input)
    except ValueError:
        print("Entrada inválida: escribe un número entero.")
    except UnderageRegistrationError as exc:
        print(f"Error de validación: {exc}")
    except ExceededAgeLimitError as exc:
        print(f"Error de validación: {exc}")
    finally:
        print("Ejecución finalizada.")


main()