function [X, Y, Z] = kinematyka_prosta(theta_0_deg, theta_1_deg, theta_2_deg, l_0, l_1, l_2)
    % Używamy bezpośrednio funkcji operujących na stopniach (sind, cosd).
    
    R = -l_1 * sind(theta_1_deg) + l_2 * sind(theta_1_deg + theta_2_deg);

    X = l_1 * cosd(theta_1_deg) - l_2 * cosd(theta_1_deg + theta_2_deg);
    
    Y = l_0 * cosd(theta_0_deg) - R * sind(theta_0_deg);
    
    Z = l_0 * sind(theta_0_deg) + R * cosd(theta_0_deg);
end