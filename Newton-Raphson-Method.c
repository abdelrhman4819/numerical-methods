
#include <stdio.h>
#include <math.h>
#include <ctype.h>
#include "tinyexpr.h"
#include "Newton-Raphson-Method.h"

void newton_raphson_input()
{
    double x;
    int error;
    char choice;
    double perr[2];
    double p, fp, dfp;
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

    printf("Enter the initial guess:\n");
    scanf("%lf", &p);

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
                x = p;
                fp = te_eval(parsed_function);

                x = p + 0.000001;
                double f1 = te_eval(parsed_function);

                x = p - 0.000001;
                double f2 = te_eval(parsed_function);

                dfp = (f1 - f2) / 0.000002;// هنا ده طريقه تاني لحساب التفاضل  عشان يعوض بيها تحت

                if (fabs(dfp) < 1e-12)
                {
                    printf("Derivative is zero!\n");
                    te_free(parsed_function);
                    return;
                }

                p = p - (fp / dfp);
            }

            x = p;
            fp = te_eval(parsed_function);

            printf("The P = %lf and the f(P) = %lf\n", p, fp);
            break;

        case 'e':

            printf("Enter the error for the stopping condition:\n");
            scanf("%lf", &err);

            perr[0] = p;
            int count = 0;
            do
            {
                x = p;
                fp = te_eval(parsed_function);

                x = p + 0.000001;
                double f1 = te_eval(parsed_function);

                x = p - 0.000001;
                double f2 = te_eval(parsed_function);

                dfp = (f1 - f2) / 0.000002;

                if (fabs(dfp) < 1e-12)
                {
                    printf("Derivative is zero!\n");
                    te_free(parsed_function);
                    return;
                }

                p = p - (fp / dfp);

                perr[1] = p;

                current_error = fabs(perr[1] - perr[0]);

                perr[0] = perr[1];

            } while (current_error > err && ++count < 1000);

            if (fabs(fp) > 0.01)
                printf("Warning: this may not be a root.\n");

            x = p;
            fp = te_eval(parsed_function);

            printf("The P = %lf and the f(P) = %lf\n", p, fp);
            break;

        default:

            printf("You entered wrong input!\n");
            break;
    }

    te_free(parsed_function);
}
