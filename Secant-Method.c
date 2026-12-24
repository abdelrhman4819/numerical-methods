
#include <stdio.h>
#include <math.h>
#include <ctype.h>
#include "tinyexpr.h"
#include "Secant-Method.h"

void secant_input()
{
    double x;
    int error;
    char choice;
    double perr[2];
    double x0, x1, p, f0, f1, fp;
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

    printf("Enter the first initial guess (x0):\n");
    scanf("%lf", &x0);

    printf("Enter the second initial guess (x1):\n");
    scanf("%lf", &x1);

    x = x0;
    f0 = te_eval(parsed_function);

    x = x1;
    f1 = te_eval(parsed_function);

    printf("\nDEBUG RESULTS:\n");
    printf("x0 = %lf\n", x0);
    printf("x1 = %lf\n", x1);
    printf("f0 = %lf\n", f0);
    printf("f1 = %lf\n", f1);
    printf("Denominator = %lf\n", f0 - f1);

    if (f0 == 0)
{
    printf("The P = %lf and the f(P) = %lf\n", x0, f0);
    te_free(parsed_function);
    return;
}

if (f1 == 0)
{
    printf("The P = %lf and the f(P) = %lf\n", x1, f1);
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
                if (fabs(f1 - f0) < 1e-12)//مش فاهم ايه الرقم ده
                {
                    printf("Division by zero!\n");
                    te_free(parsed_function);
                    return;
                }

                p = x1 - (f1 * (x0 - x1)) / (f0 - f1);

                x = p;
                fp = te_eval(parsed_function);

                x0 = x1;
                f0 = f1;

                x1 = p;
                f1 = fp;
            }

            printf("The P = %lf and the f(P) = %lf\n", p, fp);
            break;

        case 'e':

            printf("Enter the error for the stopping condition:\n");
            scanf("%lf", &err);

            p = x1;
            perr[0] = p;
            int count = 0; //تحت تحت
            do
            {
                if (fabs(f1 - f0) < 1e-12)
                {
                    printf("Division by zero!\n");
                    te_free(parsed_function);
                    return;
                }

                p = x1 - (f1 * (x0 - x1)) / (f0 - f1);

                x = p;
                fp = te_eval(parsed_function);

                perr[1] = p;

                current_error = fabs(perr[1] - perr[0]);

                x0 = x1;
                f0 = f1;

                x1 = p;
                f1 = fp;

                perr[0] = perr[1];

            } while (current_error > err && ++count < 1000);//قول لشات ليه عمل ده

            if (fabs(fp) > err)
{
            printf("Warning: The result may not be an accurate root.\n");
}

            printf("The P = %lf and the f(P) = %lf\n", p, fp);
            break;

        default:

            printf("You entered wrong input!\n");
            break;
    }

    te_free(parsed_function);
}
