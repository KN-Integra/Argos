% =========================================================================
% parametry_systemu.m 
% GLOBALNA BAZA PARAMETRÓW DLA ROBOTA CZWORONOŻNEGO (Faza: Test 1 nogi)
% Przed uruchomieniem jakichkolwiek symulacji Simulink lub skryptów
% upewnij się, że uruchomiłeś ten plik, aby załadować zmienne do Workspace!
% =========================================================================

%% 1. PARAMETRY MECHANICZNE (Geometria i Masa)
% Zmienne kluczowe dla sekcji mechaniki (Jan) przy modelowaniu w CAD.
m_robot = 14.0;             % Docelowa masa całkowita robota [kg]
g = 9.81;                   % Przyspieszenie ziemskie [m/s^2]
liczba_nog_podporczych = 2; % Kłus (trot) - podparcie na ukos (2 nogi w kontakcie)

% Długości ramion kończyny w płaszczyźnie strzałkowej
l_0 = 0.08;                 % Przesunięcie odwodzenia w bok od osi biodra [m] 
                            % (8 cm daje miejsce na silniki typu pancake)
l_1 = 0.22;                 % Długość uda (odcinek biodro-kolano) [m]
l_2 = 0.22;                 % Długość goleni (odcinek kolano-stopa) [m]

%% 2. OBCIĄŻENIA STATYCZNE I DYNAMICZNE
% Estymacja sił dla pojedynczej nogi.
F_stat = (m_robot * g) / liczba_nog_podporczych; % Obciążenie 1 nogi w staniu/kłusie [N]
przeciazenie_dyn = 2.5;     % Mnożnik uderzenia (np. zeskoczenie) [G]
F_dyn = F_stat * przeciazenie_dyn; % Szczytowa siła dla amortyzacji (~171-184 N) [N]

% Zalecana "Home Position" (statyczny punkt odniesienia do obliczeń)
Z_home = -0.30;             % Domyślna wysokość stopy względem biodra [m]
X_home = 0.0;               % Stopa idealnie w pionie pod osią biodra [m]

%% 3. PARAMETRY NAPĘDU I ELEKTRONIKI (Zasilanie i FOC)
% Dane dla modułu silnik + przekładnia (np. na bazie EU Motors U8108 KV100
% Kluczowe dla koordynacji prądowej (Dział elektroniki)

U_bat = 44.4;               % Napięcie pakietu zasilającego (12S LiPo) [V]
K_v = 100;                  % Stała prędkości silnika [RPM/V]
K_t = 9.55 / K_v;           % Stała momentu obrotowego (~0.0955 Nm/A) [Nm/A]
R_int = 0.096;              % Wewnętrzna rezystancja międzyfazowa silnika [Ohm] (96 mOhm)

i_gear = 8.0;               % Przełożenie przekładni planetarnej (8:1)
eta_gear = 0.85;            % Szacunkowa sprawność mechaniczna przekładni (85%)
I_max_foc = 40.0;           % Twardy limit prądu fazowego na sterowniku STM32 [A]

%% 4. (Opcjonalnie) PARAMETRY WIRTUALNEJ SPRĘŻYNY (PD)
% Do wykorzystania przy strojeniu amortyzacji lądowania w Simulinku.
Kp_impedance = 150;         % Programowa sztywność wirtualnej sprężyny (do dostrojenia)
Kd_impedance = 5;           % Programowe tłumienie uderzeń (do dostrojenia)

disp('Parametry systemu zostały poprawnie załadowane do Workspace.');