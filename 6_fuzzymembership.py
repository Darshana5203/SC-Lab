1. Triangular Membership Function (trimf)
x = 0:0.1:10;
y = trimf(x, [3 6 10]);
plot(x, y);
xlabel('Triangular MF, p = [3 6 10]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Triangular Membership Function');

2. Trapezoidal Membership Function (trapmf)
x = 0:0.1:10;
y = trapmf(x, [1 4 6 9]);
plot(x, y);
xlabel('Trapezoidal MF, p = [1 4 6 9]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Trapezoidal Membership Function');

3. Generalized Bell MF (gbellmf)
x = 0:0.1:10;
y = gbellmf(x, [1 4 7]);   % [a b c]
plot(x, y);
xlabel('Bell MF, p = [1 4 7]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Generalized Bell Membership Function');

4. Sigmoidal MF (sigmf)
x = 0:0.1:10;
y = sigmf(x, [1 4]);   % [a c]
plot(x, y);
xlabel('Sigmoidal MF, p = [1 4]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Sigmoidal Membership Function');

5. S-shaped MF (smf)
x = 0:0.1:10;
y = smf(x, [1 4]);
plot(x, y);
xlabel('S-MF, p = [1 4]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('S-shaped Membership Function');

6. Z-shaped MF (zmf)
x = 0:0.1:10;
y = zmf(x, [1 4]);
plot(x, y);
xlabel('Z-MF, p = [1 4]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Z-shaped Membership Function');

7. Pi-shaped MF (pimf)
x = 0:0.1:10;
y = pimf(x, [1 4 5 7]);
plot(x, y);
xlabel('Pi MF, p = [1 4 5 7]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Pi-shaped Membership Function');

8. Gaussian MF (gaussmf)
x = 0:0.1:10;
y = gaussmf(x, [1 4]);   % [sigma mean]
plot(x, y);
xlabel('Gaussian MF, p = [1 4]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Gaussian Membership Function');

9. Gaussian2 MF (gauss2mf)
x = 0:0.1:10;
y = gauss2mf(x, [1 4 5 7]);
plot(x, y);
xlabel('Gaussian2 MF, p = [1 4 5 7]');
ylabel('Fuzziness');
ylim([-0.05 1.05]);
title('Gaussian 2 Membership Function');

