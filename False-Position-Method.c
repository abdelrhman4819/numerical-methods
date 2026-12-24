#include <stdio.h>
#include <math.h>
#include <ctype.h>
#include "tinyexpr.h"
#include "False-Position-Method.h"

void false_position_input()
{
    double x;
    int error;
    char choice;
    double perr[2];
    double a, b, p, fa, fb, fp;
    double err, current_error;
    int max;
    char function[100];

    te_variable vars[] = {
        {"x", &x}
    };

    printf("Enter the function:\n");
    fgets(function, sizeof(function), stdin);

    te_expr *parsed_function;
    parsed_function = te_compile(function, vars, 1, &error);

    if (parsed_function == NULL)
    {
        printf("Invalid function!\n");
        return;
    }

    printf("Enter the first value of the interval (a):\n");
    scanf("%lf", &a);

    printf("Enter the second value of the interval (b):\n");
    scanf("%lf", &b);

    x = a;
    fa = te_eval(parsed_function);

    x = b;
    fb = te_eval(parsed_function);

    if (fa * fb >= 0)
    {
        printf("The f(a) and f(b) must have opposite signs!\n");
        te_free(parsed_function);
        return;
    }

    printf("Choose the stopping condition:\n");
    printf("1 - For max iteration enter i\n");
    printf("2 - For error condition enter e\n");

    scanf(" %c", &choice);

    switch (tolower(choice))
    {
        case 'i':

            printf("Enter the max number of iterations:\n");
            scanf("%d", &max);

            for (int i = 0; i < max; i++)
            {
                p = b - (fb * (a - b)) / (fa - fb);

                x = p;
                fp = te_eval(parsed_function);

                if (fa * fp < 0)
                {
                    b = p;
                    fb = fp;
                }
                else
                {
                    a = p;
                    fa = fp;
                }
            }

            printf("The P = %lf and the f(P) = %lf\n", p, fp);
            break;

        case 'e':

            printf("Enter the error for the stopping condition:\n");
            scanf("%lf", &err);

            p = b - (fb * (a - b)) / (fa - fb);

            x = p;
            fp = te_eval(parsed_function);

            perr[0] = p;

            do
            {
                p = b - (fb * (a - b)) / (fa - fb);

                x = p;
                fp = te_eval(parsed_function);

                perr[1] = p;

                if (fa * fp < 0)
                {
                    b = p;
                    fb = fp;
                }
                else
                {
                    a = p;
                    fa = fp;
                }

                current_error = fabs(perr[1] - perr[0]);

                perr[0] = perr[1];

            } while (current_error > err);

            printf("The P = %lf and the f(P) = %lf\n", p, fp);
            break;

        default:

            printf("You entered wrong input!\n");
            break;
    }
    te_free(parsed_function);
}
