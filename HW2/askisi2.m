function askisi2()

%% -------------------------------------------------
%% Exercise 2.1 - Truth Table Verification
%% -------------------------------------------------

disp(' ');
disp('Exercise 2.1 - Truth Table Verification');
disp(' ');

fprintf('a b c | e f d\n');
fprintf('--------------\n');

for a = 0:1
    for b = 0:1
        for c = 0:1

            e = a & b;
            f = ~c;
            d = e & f;

            fprintf('%d %d %d | %d %d %d\n', ...
                    a, b, c, e, f, d);

        end
    end
end


%% -------------------------------------------------
%% Exercise 2.2 - Signal Probabilities
%% -------------------------------------------------

disp(' ');
disp('Exercise 2.2 - Signal Probabilities');
disp(' ');

input1sp = 0.5;
input2sp = 0.5;
input3sp = 0.5;

fprintf('Input probabilities:\n');
fprintf('a = %.4f\n', input1sp);
fprintf('b = %.4f\n', input2sp);
fprintf('c = %.4f\n\n', input3sp);

e = sp2AND(input1sp, input2sp);
f = spNOT(input3sp);
d = sp2AND(e, f);

fprintf('\nFinal signal probabilities:\n');
fprintf('e = %.6f\n', e);
fprintf('f = %.6f\n', f);
fprintf('d = %.6f\n', d);


%% -------------------------------------------------
%% Exercise 2.3 - Monte Carlo Simulation
%% -------------------------------------------------

disp(' ');
disp('Exercise 2.3 - Monte Carlo Simulation');
disp(' ');

N = [10, 100, 4215];

resultE = zeros(size(N));
resultF = zeros(size(N));
resultD = zeros(size(N));

for k = 1:length(N)

    MonteCarloSize = N(k);

    Workload = zeros(MonteCarloSize, 3);

    for i = 1:MonteCarloSize

        Workload(i,1) = round(rand());
        Workload(i,2) = round(rand());
        Workload(i,3) = round(rand());

    end

    switchesE = 0;
    switchesF = 0;
    switchesD = 0;

    previousE = Workload(1,1) & Workload(1,2);
    previousF = ~Workload(1,3);
    previousD = previousE & previousF;

    for i = 2:MonteCarloSize

        currentE = Workload(i,1) & Workload(i,2);
        currentF = ~Workload(i,3);
        currentD = currentE & currentF;

        if currentE ~= previousE
            switchesE = switchesE + 1;
        end

        if currentF ~= previousF
            switchesF = switchesF + 1;
        end

        if currentD ~= previousD
            switchesD = switchesD + 1;
        end

        previousE = currentE;
        previousF = currentF;
        previousD = currentD;

    end

    resultE(k) = switchesE / (MonteCarloSize - 1);
    resultF(k) = switchesF / (MonteCarloSize - 1);
    resultD(k) = switchesD / (MonteCarloSize - 1);

    fprintf('N = %d\n', MonteCarloSize);
    fprintf('Switching Activity e = %.6f\n', resultE(k));
    fprintf('Switching Activity f = %.6f\n', resultF(k));
    fprintf('Switching Activity d = %.6f\n\n', resultD(k));

end


%% -------------------------------------------------
%% Plot Results
%% -------------------------------------------------

figure;

plot(N, resultE, '-o');
hold on;

plot(N, resultF, '-o');
plot(N, resultD, '-o');

xlabel('Workload Size N');
ylabel('Switching Activity');
title('HW2 - Monte Carlo Switching Activity');

legend('e', 'f', 'd');

grid on;

if ~exist('figures', 'dir')
    mkdir('figures');
end

saveas(gcf, 'figures/hw2_3_monte_carlo_results.png');

hold off;


disp(' ');
disp('======================================');
disp('HW2 completed');
disp('======================================');

endfunction


%% -------------------------------------------------
%% AND Gate Signal Probability
%% -------------------------------------------------

function s = sp2AND(input1sp, input2sp)

    printf("AND Gate for input probabilities (%f %f):\n", ...
           input1sp, input2sp);

    s = input1sp * input2sp;

    esw = 2 * s * (1 - s);

    printf("Signal Probability = %f\n", s);
    printf("Switching Activity = %f\n", esw);

endfunction


%% -------------------------------------------------
%% NOT Gate Signal Probability
%% -------------------------------------------------

function s = spNOT(input1sp)

    printf("NOT Gate for input probability (%f):\n", ...
           input1sp);

    s = 1 - input1sp;

    esw = 2 * s * (1 - s);

    printf("Signal Probability = %f\n", s);
    printf("Switching Activity = %f\n", esw);

endfunction
