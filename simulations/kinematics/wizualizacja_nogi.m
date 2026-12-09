

function wizualizacja_nogi()

    %% PARAMETRY GEOMETRII

    l0 = 0.08;
    l1 = 0.22;
    l2 = 0.22;


    %% OKNO

    fig = figure( ...
        'Name', 'Robot CN | Kinematyka nogi', ...
        'NumberTitle', 'off', ...
        'Position', [200 100 1100 750], ...
        'Color', [0.94 0.94 0.94]);

    %% OBSZAR 3D

    ax = axes('Parent', fig, ...
        'Position', [0.08 0.27 0.84 0.68]);

    hold(ax, 'on');
    grid(ax, 'on');
    axis(ax, 'equal');

    xlabel(ax, 'X [m]');
    ylabel(ax, 'Y [m]');
    zlabel(ax, 'Z [m]');

    title(ax, 'Model kinematyczny nogi robota CN');

    xlim(ax, [-0.5 0.5]);
    ylim(ax, [-0.5 0.5]);
    zlim(ax, [-0.5 0.5]);

    view(ax, 45, 25);

    %% ELEMENTY NOGI

    h1 = plot3(ax, nan, nan, nan, ...
        'k-', 'LineWidth', 5);

    h2 = plot3(ax, nan, nan, nan, ...
        'b-', 'LineWidth', 6);

    h3 = plot3(ax, nan, nan, nan, ...
        'r-', 'LineWidth', 6);

    joints = scatter3(ax, nan, nan, nan, ...
        100, 'filled');

    %% SUWAKI

    % Theta 0

    uicontrol(fig, 'Style', 'text', ...
        'Position', [100 175 180 25], ...
        'String', 'Theta 0: odwodzenie', ...
        'FontSize', 11);

    s0 = uicontrol(fig, 'Style', 'slider', ...
        'Position', [100 155 250 20], ...
        'Min', -45, 'Max', 45, 'Value', 0);

    v0 = uicontrol(fig, 'Style', 'text', ...
        'Position', [365 150 70 30], ...
        'String', '0 deg', 'FontSize', 11);

    % Theta 1

    uicontrol(fig, 'Style', 'text', ...
        'Position', [100 110 180 25], ...
        'String', 'Theta 1: biodro', ...
        'FontSize', 11);

    s1 = uicontrol(fig, 'Style', 'slider', ...
        'Position', [100 90 250 20], ...
        'Min', 90, 'Max', 180, 'Value', 90);

    v1 = uicontrol(fig, 'Style', 'text', ...
        'Position', [365 85 70 30], ...
        'String', '90 deg', 'FontSize', 11);

    % Theta 2

    uicontrol(fig, 'Style', 'text', ...
        'Position', [550 175 180 25], ...
        'String', 'Theta 2: kolano', ...
        'FontSize', 11);

    s2 = uicontrol(fig, 'Style', 'slider', ...
        'Position', [550 155 250 20], ...
        'Min', 90, 'Max', 180, 'Value', 180);

    v2 = uicontrol(fig, 'Style', 'text', ...
        'Position', [815 150 70 30], ...
        'String', '180 deg', 'FontSize', 11);

    %% OBSLUGA SUWAKOW

    s0.Callback = @(src, event) updateLeg();
    s1.Callback = @(src, event) updateLeg();
    s2.Callback = @(src, event) updateLeg();

    % Pierwsze rysowanie

    updateLeg();

    %% FUNKCJA AKTUALIZUJACA MODEL

    function updateLeg()

        % Pobranie katow

        t0 = s0.Value;
        t1 = s1.Value;
        t2 = s2.Value;

        % Aktualizacja etykiet

        v0.String = sprintf('%.1f deg', t0);
        v1.String = sprintf('%.1f deg', t1);
        v2.String = sprintf('%.1f deg', t2);

        %% PUNKTY GEOMETRII

        % Początek ukladu

        O = [0 0 0];

        % Biodro

        H = [0, ...
             l0*cosd(t0), ...
             l0*sind(t0)];

        % Kolano

        Kx = l1*cosd(t1);
        Kr = -l1*sind(t1);

        K = [Kx, ...
             l0*cosd(t0) - Kr*sind(t0), ...
             l0*sind(t0) + Kr*cosd(t0)];

        % Stopa

        R = -l1*sind(t1) ...
            + l2*sind(t1+t2);

        X = l1*cosd(t1) ...
            - l2*cosd(t1+t2);

        Y = l0*cosd(t0) - R*sind(t0);

        Z = l0*sind(t0) + R*cosd(t0);

        F = [X Y Z];

        %% AKTUALIZACJA RYSUNKU

        set(h1, ...
            'XData', [O(1) H(1)], ...
            'YData', [O(2) H(2)], ...
            'ZData', [O(3) H(3)]);

        set(h2, ...
            'XData', [H(1) K(1)], ...
            'YData', [H(2) K(2)], ...
            'ZData', [H(3) K(3)]);

        set(h3, ...
            'XData', [K(1) F(1)], ...
            'YData', [K(2) F(2)], ...
            'ZData', [K(3) F(3)]);

        set(joints, ...
            'XData', [O(1) H(1) K(1) F(1)], ...
            'YData', [O(2) H(2) K(2) F(2)], ...
            'ZData', [O(3) H(3) K(3) F(3)]);

        %% INFORMACJE O POZYCJI

        title(ax, sprintf( ...
            'Stopa: X = %.3f | Y = %.3f | Z = %.3f [m]', ...
            X, Y, Z));

        drawnow limitrate;

    end

end
