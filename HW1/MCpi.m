clear;
clc;

N = [10, 100, 1000, 4215, 10000];

a = 1;
r = a / 2;

results = zeros(size(N));

for k = 1:length(N)

    insideCircle = 0;

    for i = 1:N(k)

        x = -r + 2*r*rand();
        y = -r + 2*r*rand();

        if (x^2 + y^2 <= r^2)
            insideCircle = insideCircle + 1;
        end

    end

    piEstimate = 4 * insideCircle / N(k);
    results(k) = piEstimate;

    fprintf('N = %d -> pi = %.8f\n', N(k), piEstimate);

end

figure;
plot(N, results, '-o');
xlabel('Number of points N');
ylabel('Estimated value of pi');
title('Monte Carlo Estimation of Pi');
grid on;