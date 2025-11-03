#include <stdio.h>

int main() {
    float base, altura, area;

    // Solicitar datos al usuario
    printf("Introduce la base del triángulo: ");
    scanf("%f", &base);

    printf("Introduce la altura del triángulo: ");
    scanf("%f", &altura);

    // Calcular el área
    area = 0.5 * base * altura;

    // Mostrar el resultado
    printf("El área del triángulo es: %.2f\n", area);

    return 0;
}
