% =======================================================================
% Analiza Momentów w Funkcji Kątów (Statyka 3D dla robota czworonożnego)
% Oparta na odręcznej kinematyce prostej i odwrotnej z notatek.
% =======================================================================


%% 1. Parametry geometryczne i siłowe
l0 = l_0; % Ramię odwodzenia (m) [Zgodnie z weryfikacją osi Y]
l1 = l_1; % Długość uda (m)
l2 = l_2; % Długość goleni (m)

% Wektor stałej siły reakcji podłoża (np. podczas stania)
% Oś Z to pion (nacisk grawitacyjny w dół), brak sił pobocznych.
F = [0; 0; -170]; % [F_x, F_y, F_z] w Niutonach

%% 2. Definicja przestrzeni kątowej do przeskanowania
% Skanujemy sensowny zakres pracy robota. Kąty wyrażone w STOPNIACH.
theta1_zakres = linspace(90, 180, 50);  % Zgięcie biodra (udo)
theta2_zakres = linspace(90, 180, 50); % Zgięcie kolana

% Tworzymy siatkę (grid) do wykresów przestrzennych (Heatmap)
[THETA1_deg, THETA2_deg] = meshgrid(theta1_zakres, theta2_zakres);

% Zamiana na radiany dla funkcji trygonometrycznych wewnątrz pętli
THETA1 = deg2rad(THETA1_deg);
THETA2 = deg2rad(THETA2_deg);

% Ustawiamy stały kąt odwodzenia na 0 stopni (noga pionowo, bez "rozkroku")
theta0_deg = 0; 
theta0 = deg2rad(theta0_deg);

%% 3. Inicjalizacja macierzy wynikowych
Tau_odwodzenie = zeros(size(THETA1));
Tau_biodro     = zeros(size(THETA1));
Tau_kolano     = zeros(size(THETA1));
Poprawnosc_pozycji = true(size(THETA1));

%% 4. Obliczenia momentów (Macierz Jacobiana) w pętli
for i = 1:size(THETA1, 1)
    for j = 1:size(THETA1, 2)
        
        t1 = THETA1(i,j);
        t2 = THETA2(i,j);
        t0 = theta0;
        
        % -----------------------------------------------------------------
        % Zmienna pomocnicza R (rzut Z_leg)[cite: 1]
        R_val = -l1 * sin(t1) + l2 * sin(t1 + t2);
        
        % Wyliczenie składowych pochodnych do Macierzy Jacobiana.
        % Zróżniczkowane analitycznie z Twoich wzorów:
        % X = l1*cos(t1) - l2*cos(t1+t2)
        % Y = l0*cos(t0) - R*sin(t0)
        % Z = l0*sin(t0) + R*cos(t0)
        
        term_x = -l1*sin(t1) + l2*sin(t1+t2); % dX/dt1
        
        % Wiersz X
        J11 = 0; 
        J12 = -l1*sin(t1) + l2*sin(t1+t2);
        J13 = l2*sin(t1+t2);
        
        % Wiersz Y
        J21 = -l0*sin(t0) - R_val*cos(t0);
        J22 = ( -l1*cos(t1) + l2*cos(t1+t2) ) * -sin(t0);
        J23 = ( l2*cos(t1+t2) ) * -sin(t0);
        
        % Wiersz Z
        J31 = l0*cos(t0) - R_val*sin(t0);
        J32 = ( -l1*cos(t1) + l2*cos(t1+t2) ) * cos(t0);
        J33 = ( l2*cos(t1+t2) ) * cos(t0);
        
        J = [J11, J12, J13;
             J21, J22, J23;
             J31, J32, J33];
             
        % -----------------------------------------------------------------
        % Obliczenie wektora momentów tau = J^T * F
        tau = J' * F;
        
        Tau_odwodzenie(i,j) = abs(tau(1));
        Tau_biodro(i,j)     = abs(tau(2));
        Tau_kolano(i,j)     = abs(tau(3));
        
        % Zabezpieczenie fizyczne: kolano nie może wygiąć się "w drugą stronę"
        % lub wbić stopy w korpus psa. Ograniczenie geometrii:
        if R_val > -0.05 
            Poprawnosc_pozycji(i,j) = false;
        end
    end
end

% Wymazanie niemożliwych geometrycznie punktów z wykresów
Tau_odwodzenie(~Poprawnosc_pozycji) = NaN;
Tau_biodro(~Poprawnosc_pozycji) = NaN;
Tau_kolano(~Poprawnosc_pozycji) = NaN;

%% 5. Generowanie map przestrzeni (Heatmapy)
figure('Name', 'Analiza Momentów Obrotowych', 'Position', [100, 100, 1200, 400]);

% Wykres: Moment w Stawie Biodrowym
subplot(1, 3, 1);
contourf(THETA1_deg, THETA2_deg, Tau_biodro, 25, 'LineColor', 'none');
colorbar; colormap(jet);
title({'Moment w BIODRZE (\tau_1)', 'Zależność od kątów zgięcia'});
xlabel('Kąt uda \theta_1 [\circ]');
ylabel('Kąt kolana \theta_2 [\circ]');

% Wykres: Moment w Stawie Kolanowym
subplot(1, 3, 2);
contourf(THETA1_deg, THETA2_deg, Tau_kolano, 25, 'LineColor', 'none');
colorbar; colormap(jet);
title({'Moment w KOLANIE (\tau_2)', 'Zależność od kątów zgięcia'});
xlabel('Kąt uda \theta_1 [\circ]');
ylabel('Kąt kolana \theta_2 [\circ]');

% Wykres: Różnica między silnikami (Gdzie silniki pracują nierówno)
subplot(1, 3, 3);
contourf(THETA1_deg, THETA2_deg, Tau_odwodzenie, 25, 'LineColor', 'none');
colorbar; colormap(parula);
title({'Tau odwodzenie', 'tau3 [Nm]'});
xlabel('Kąt uda \theta_1 [\circ]');
ylabel('Kąt kolana \theta_2 [\circ]');