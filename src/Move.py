# Simulate phonon movement and boundary scattering process.
# ###################################################################
from math import pi, cos, sin, sqrt
from random import random
from Config import lx, ly, LZ, dt


def move(phon):
    ns = phon[0]
    wf = phon[1]
    branch = phon[2]
    qi = phon[3]
    wi = phon[4]
    vg = phon[5]
    phi = phon[6]
    costheta = phon[7]
    x = phon[8]
    y = phon[9]
    z = phon[10]
    Ti = phon[11]
    vgx = vg * sqrt(1 - costheta ** 2) * cos(phi)
    vgy = vg * sqrt(1 - costheta ** 2) * sin(phi)
    vgz = vg * costheta
    dx = vgx * dt
    dy = vgy * dt
    dz = vgz * dt
    if 0 < z + dz < LZ:
        if 0 <= x + dx <= lx and 0 <= y + dy <= ly:
            xx = x + dx
            yy = y + dy
            zz = z + dz
        elif 0 <= x + dx <= lx and y + dy > ly:
            x_x = x + (ly - y) * dx / dy
            t_t = dt * ((ly - y) / dy)
            y_y = ly
            z_z = z + t_t * vgz
            r1 = random()
            if r1 <= wf:
                phi = 2 * pi - phi
                xx = x + dx
                yy = ly + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * sin(phi)
                zz = z + dz
            else:
                r2 = random()
                r3 = random()
                phi = pi + r2 * pi
                costheta = 2 * r3 - 1
                xx = x_x + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * cos(phi)
                yy = y_y + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * sin(phi)
                zz = z_z + (dt - t_t) * vg * costheta
                if xx < 0:
                    xx = 0
                elif xx > lx:
                    xx = lx
        elif 0 <= x + dx <= lx and y + dy < 0:
            x_x = x + (0 - y) * dx / dy
            t_t = dt * ((0 - y) / dy)
            y_y = 0
            z_z = z + t_t * vgz
            r1 = random()
            if r1 <= wf:
                phi = 2 * pi - phi
                xx = x + dx
                yy = 0 + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * sin(phi)
                zz = z + dz
            else:
                r2 = random()
                r3 = random()
                phi = r2 * pi
                costheta = 2 * r3 - 1
                xx = x_x + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * cos(phi)  # 漫散射后的坐标=散射点坐标+散射后的运动
                yy = y_y + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * sin(phi)
                zz = z_z + (dt - t_t) * vg * costheta
                if xx < 0:
                    xx = 0
                elif xx > lx:
                    xx = lx
        elif 0 <= y + dy <= ly and x + dx > lx:
            x_x = lx
            t_t = dt * ((lx - x) / dx)
            y_y = y + (lx - x) * dy / dx
            z_z = z + t_t * vgz
            r1 = random()
            if r1 <= wf:
                phi = 3 * pi - phi
                xx = lx + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * cos(phi)
                yy = y + dy
                zz = z + dz
            else:
                r2 = random()
                r3 = random()
                phi = 0.5 * pi + r2 * pi
                costheta = 2 * r3 - 1
                xx = x_x + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * cos(phi)
                yy = y_y + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * sin(phi)
                zz = z_z + (dt - t_t) * vg * costheta
                if yy < 0:
                    yy = 0
                elif yy > ly:
                    yy = ly
        elif 0 <= y + dy <= ly and x + dx < 0:
            x_x = 0
            t_t = dt * ((0 - x) / dx)
            y_y = y + (0 - x) * dy / dx
            z_z = z + t_t * vgz
            r1 = random()
            if r1 <= wf:
                phi = 3 * pi - phi
                xx = 0 + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * cos(phi)
                yy = y + dy
                zz = z + dz
            else:
                r2 = random()
                r3 = random()
                phi = 1.5 * pi + r2 * pi
                costheta = 2 * r3 - 1
                xx = x_x + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * cos(phi)
                yy = y_y + (dt - t_t) * vg * sqrt(1 - costheta ** 2) * sin(phi)
                zz = z_z + (dt - t_t) * vg * costheta
                if yy < 0:
                    yy = 0
                elif yy > ly:
                    yy = ly
        elif lx < x + dx and y + dy > ly:
            r2 = random()
            xx = x
            yy = y
            zz = z + dz
            phi = 1.25 * pi + (2 * r2 - 1) * 0.25 * pi
            r1 = random()
            if r1 > wf:
                r3 = random()
                costheta = 2 * r3 - 1
        elif x + dx < 0 and y + dy > ly:
            r2 = random()
            xx = x
            yy = y
            zz = z + dz
            phi = 1.75 * pi + (2 * r2 - 1) * 0.25 * pi
            r1 = random()
            if r1 > wf:
                r3 = random()
                costheta = 2 * r3 - 1
        elif x + dx < 0 and y + dy < 0:
            r2 = random()
            xx = x
            yy = y
            zz = z + dz
            phi = 0.25 * pi + (2 * r2 - 1) * 0.25 * pi
            r1 = random()
            if r1 > wf:
                r3 = random()
                costheta = 2 * r3 - 1
        elif lx < x + dx and y + dy < 0:
            r2 = random()
            xx = x
            yy = y
            zz = z + dz
            phi = 0.75 * pi + (2 * r2 - 1) * 0.25 * pi
            r1 = random()
            if r1 > wf:
                r3 = random()
                costheta = 2 * r3 - 1
    elif z + dz <= 0 or z + dz >= LZ:
        ns = 0
        wf = 0
        branch = 0
        qi = 0
        wi = 0
        vg = 0
        phi = 0
        costheta = 0
        xx = 0
        yy = 0
        zz = 0
        Ti = 0
    return ns, wf, branch, qi,  wi, vg, phi, costheta, xx, yy, zz, Ti
