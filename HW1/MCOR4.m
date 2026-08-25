clear;
clc;

N = [10, 20, 30, 4215];

Workload = [0 0 0 0;
            1 1 1 1;
            0 0 0 1;
            1 1 1 1;
            0 1 0 1];

results = zeros(size(N));

for k = 1:length(N)

    CurrentWorkload = Workload;

    for i = 1:N(k)
        CurrentWorkload = [CurrentWorkload;
            round(rand()), ...
            round(rand()), ...
            round(rand()), ...
            round(rand())];
    end

    vectorsNumber = size(CurrentWorkload, 1);

    gateOutput = CurrentWorkload(1,1) || ...
                 CurrentWorkload(1,2) || ...
                 CurrentWorkload(1,3) || ...
                 CurrentWorkload(1,4);

    switchesNumber = 0;

    for i = 2:vectorsNumber

        NewGateOutput = CurrentWorkload(i,1) || ...
                        CurrentWorkload(i,2) || ...
                        CurrentWorkload(i,3) || ...
                        CurrentWorkload(i,4);

        if gateOutput ~= NewGateOutput
            switchesNumber = switchesNumber + 1;
        end

        gateOutput = NewGateOutput;

    end

    SwitchingActivity = switchesNumber / (vectorsNumber - 1);
    results(k) = SwitchingActivity;

    fprintf('N = %d -> Switching Activity = %.6f\n', ...
            N(k), SwitchingActivity);

end

figure;
plot(N, results, '-o');
xlabel('Number of input vectors N');
ylabel('Switching Activity');
title('Monte Carlo Switching Activity of 4-input OR Gate');
grid on;

if ~exist('figures', 'dir')
    mkdir('figures');
end
