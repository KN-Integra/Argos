%% Parametry silnika i regulatorów – silnik ARGOS
%  Dane z: Argos-repo/simulations/bldc_motor/silnik_BLDC_paramtery.m
%  Struktura i metoda doboru nastaw jak w pracy S. Bianchi (PoliMi 2017), rozdz. 3.4.

%% --- Silnik ---
R_int = 0.096;              % rezystancja międzyfazowa z noty [Ohm]
L_int = 220e-6;             % indukcyjność międzyfazowa z noty [H]
R    = R_int/2;             % rezystancja fazy (gwiazda) = 0.048 Ohm
L    = L_int/2;             % indukcyjność fazy = 110 uH
Kv   = 100;                 % [rpm/V] z noty
p    = 6;                   % pary biegunów (12 biegunów) - SPRAWDZIĆ liczbą magnesów
J    = 0.0003;              % bezwładność wirnika (estymata) [kg m^2]

% Strumień z Kv: Kv odnosi się do szczytowego BEMF międzyfazowego,
% blok PMSM oczekuje szczytowego strumienia fazy.
Ke_LL = 60/(2*pi*Kv);       % [V/(rad/s)] szczyt międzyfazowo = 0.0955
psi   = Ke_LL/sqrt(3)/p;    % strumień fazy [Wb] = 0.00919
Kt    = 1.5*p*psi;          % stała momentu FOC [Nm/A] = 0.0827

%% --- Zasilanie ---
Vdc  = 44.4;                % 12S LiPo [V]
Vmax = Vdc/2;               % maks. amplituda napięcia fazowego (PWM sinus) [V]

%% --- Tarcie (blok Simscape 'Friction'): T = T_c*sign(w) + B*w (+ szczyt T_brk przy ruszaniu) ---
B      = 0.001;             % tarcie lepkie [Nm s/rad] - do wyznaczenia z prądu jałowego (protokół 5)
T_c    = 0.01;              % tarcie Coulomba [Nm] - ZAŁOŻONE, do zmierzenia
T_brk  = 1.1*T_c;           % moment ruszania (tarcie statyczne) [Nm], musi być >= T_c
w_brk  = 0.1;               % prędkość, przy której występuje szczyt ruszania [rad/s]

%% --- Pętla prądowa (rozdz. 3.4.1): s^2 + (Kp+R)/L s + Ki/L ---
w0_i  = 1000;               % pasmo pętli prądowej [rad/s]
xi_i  = 1;                  % tłumienie (bieguny podwójne)
Kp_i  = 2*xi_i*w0_i*L - R;  % = 0.172
Ki_i  = w0_i^2*L;           % = 110

%% --- Pętla prędkości (rozdz. 3.4.2): s^2 + Kp/J s + Ki/J ---
w0_w  = 100;                % dekadę niżej niż pętla prądowa [rad/s]
xi_w  = 1;
Kp_w  = 2*xi_w*w0_w*J;      % = 0.06
Ki_w  = w0_w^2*J;           % = 3

Iq_max = 40;                % ograniczenie prądu - prąd ciągły z noty [A]
Tmax   = Kt*Iq_max;         % ograniczenie momentu = 3.31 Nm

%% --- Falownik / PWM ---
f_pwm  = 10e3;              % częstotliwość przełączania [Hz]
T_pwm  = 1/f_pwm;
V_gate = 10;                % napięcie bramki (próg przełączania 6 V) [V]
Ron    = 1e-3;              % rezystancja tranzystora w stanie włączenia [Ohm]

%% --- Tryb pracy i obciążenie (używane przez testy_bianchi.m) ---
tryb     = 1;               % 1 = regulacja prędkości, 2 = regulacja prądu (skok iq_ref)
iq_ref   = 2;               % zadany prąd w trybie 2 [A]
J_ext    = 1e-9;            % dodatkowa bezwładność na wale [kg m^2] (1e3 = wirnik zablokowany)

%% --- Scenariusz symulacji ---
w_ref    = 200;             % zadana prędkość [rad/s] (~1910 rpm)
t_step   = 0.02;            % chwila skoku prędkości [s]
T_load   = 1.0;             % skok momentu obciążenia [Nm]
t_load   = 0.35;            % chwila przyłożenia obciążenia [s]
t_end    = 0.6;             % czas symulacji [s]

fprintf('Kt = %.4f Nm/A | psi = %.5f Wb | Kp_i = %.4f, Ki_i = %.1f | Kp_w = %.3f, Ki_w = %.2f\n', ...
        Kt, psi, Kp_i, Ki_i, Kp_w, Ki_w);
fprintf('Predkosc max (bieg jalowy) ~ %.0f rad/s (%.0f rpm)\n', Vmax/(p*psi), Vmax/(p*psi)*60/(2*pi));
