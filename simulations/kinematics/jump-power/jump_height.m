alpha_min = deg2rad(45); %[rad]
alpha_max = deg2rad(123); %[rad]
m = 23; %[kg]
l = 0.3; %[m]
h = 0.3; % desired
g = 9.81; % [m/s^2]
ratio = 8;
efficiency = 0.65;

alpha_max = deg2rad(100:160)

M_st = m*g*((sqrt(1-cos(alpha_max))-sqrt(1-cos(alpha_min)))*l+h)./(alpha_max-alpha_min)/4; %z uwzględnieniem podziału obciazenia na 4 silniki - moment na stawie
M_m = M_st/ratio/efficiency

plot(rad2deg(alpha_max), M_m), ylabel("Moment na silniku"), xlabel("maksymalny kąt w deg"), title("Wymagany moment od maksymalnego kąta dla minimalnego równego 45 deg")
