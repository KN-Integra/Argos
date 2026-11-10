%% Geometria i masa
m = 0.248; % Masa silnika [kg]
D = 0.0873; % Średnica silnika [m]
d = 0.0265; % Grubośc silnika [m]


%% Parametry elektryczne
R_int = 0.096; % Rezystancja międzyfazowa [Ohm] - do zmierzenia/z noty katalogowej
R_s = R_int / 2; % Rezystancja pojedynczej fazy [Ohm]

L_int = 0.00022; % Indukcyjność międzyfazowa [H] - do zmierzenia/z noty katalogowej
L_s = L_int / 2; % Indukcyjność pojedynczej fazy [H]

U_dc = 44.4; % Napięcie zasilania [V] (odpowiada pakietowi 12S LiPo)
I_max = 40.0; % Maksymalny prąd ciągły [A] - do ustalenia

%% Stałe silnika
K_v = 100; % Stała prędkości [rpm/V] - z noty katalogowej
K_t = 30 / (pi * K_v); %stała momentu K_t

p = 6; % Jeśli silnik ma 12 biegunów, to p = 6 (Liczba PAR biegunów) - z noty katalogowej

RPM_base = 1000; 
E_max = RPM_base / K_v; % Napięcie indukowane przy danej prędkości [V]


J = 0.0003; % Bezwładność wirnika (estymowana) [kg*m^2] - obliczyć z wymiarów geometrycznych

B = 0.001 % Damping coefficient - do policzenia na podstawie prądu jałowego