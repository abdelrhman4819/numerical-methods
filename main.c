
#include <stdio.h>
#include "Bisection-Method.h"
#include "False-Position-Method.h"
#include "Newton-Raphson-Method.h"
#include "Secant-Method.h"

int main()
{
    int choice;

    printf("================================\n");
    printf("     NUMERICAL METHODS SOLVER\n");
    printf("================================\n");

    printf("1 - Bisection Method\n");
    printf("2 - False Position Method\n");
    printf("3 - Newton-Raphson Method\n");
    printf("4 - Secant Method\n");

    printf("\nEnter your choice: ");
    scanf("%d", &choice);

    getchar();

    switch (choice)
    {
        case 1:
            bisection_input();
            break;

        case 2:
            false_position_input();
            break;

        case 3:
            newton_raphson_input();
            break;

        case 4:
            secant_input();
            break;

        default:
            printf("Invalid choice!\n");
            break;
    }

    return 0;
}


