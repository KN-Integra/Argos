function [theta_0, theta_1, theta_2] = kinematyka_odwrotna(X, Y, Z, l_0, l_1, l_2)
    R = -sqrt(Y^2 + Z^2 - l_0^2);
    theta_0 = atan2(Z*l_0 - Y*R, Y*l_0 + Z*R);
    D = (l_1^2 + l_2^2 - X^2 - R^2) / (2 * l_1 * l_2);
    theta_2 = atan2(sqrt(1-D^2),D);
    if abs(D) > 1
        error('Punkt [X, Y, Z] znajduje się poza fizycznym zasięgiem robota.');
    end
    
    A = -l_2 * cos(theta_2) + l_1;
    B = l_2 * sin(theta_2);
    theta_1 = atan2(X*B - R*A, X*A + R*B);
    
    theta_0 = rad2deg(theta_0);
    theta_1 = rad2deg(theta_1);
    theta_2 = rad2deg(theta_2);
end