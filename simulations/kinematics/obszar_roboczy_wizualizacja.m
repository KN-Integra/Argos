

%% PARAMETRY NOGI

l0 = l_0;
l1 = l_1;
l2 = l_2;

%% ZAKRESY KATOW

N0 = 60;
N1 = 90;
N2 = 90;

theta0 = linspace(-30, 30, N0);
theta1 = linspace(90, 180, N1);
theta2 = linspace(90, 180, N2);

[T0,T1,T2] = ndgrid(theta0,theta1,theta2);

%% KINEMATYKA PROSTA

R = -l1.*sind(T1) + l2.*sind(T1+T2);

X = l1.*cosd(T1) - l2.*cosd(T1+T2);

Y = l0.*cosd(T0) - R.*sind(T0);

Z = l0.*sind(T0) + R.*cosd(T0);

%% WIZUALIZACJA

figure('Color','w');

scatter3(X(:),Y(:),Z(:), ...
    2,T0(:),'filled');

hold on;
grid on;
axis equal;

xlabel('X [m]');
ylabel('Y [m]');
zlabel('Z [m]');

title('3D - przestrzen robocza nogi robota CN');

colormap turbo;

cb = colorbar;
cb.Label.String = 'Theta 0 [deg]';

view(45,25);

%% GRANICE OBSZARU

% Granica chmury punktow
P = [X(:),Y(:),Z(:)];

k = boundary(P,0.8);

trisurf(k,P(:,1),P(:,2),P(:,3), ...
    'FaceColor','cyan', ...
    'FaceAlpha',0.08, ...
    'EdgeColor','none');

%% OPIS WYKRESU

axis vis3d;
camlight;
lighting gouraud;

