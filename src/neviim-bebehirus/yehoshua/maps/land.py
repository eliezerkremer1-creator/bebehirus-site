from common import *
COAST=[(34.05,31.12),(34.24,31.30),(34.45,31.52),(34.55,31.67),(34.64,31.80),(34.75,32.05),(34.85,32.33),(34.89,32.50),(34.92,32.62),(34.96,32.82),(35.02,32.83),(35.07,32.93),(35.10,33.09),(35.20,33.27),(35.37,33.56),(35.45,33.80)]
JORDAN_UP=[(35.66,33.25),(35.62,33.07),(35.61,32.90)]
JORDAN=[(35.58,32.72),(35.56,32.50),(35.57,32.30),(35.55,32.10),(35.54,31.90),(35.55,31.76)]
DEAD=[(35.55,31.76),(35.50,31.70),(35.42,31.50),(35.40,31.30),(35.38,31.10),(35.42,31.02),(35.50,31.08),(35.55,31.25),(35.58,31.50),(35.58,31.70)]
class Map:
    def __init__(s,lon0,lon1,lat0,lat1,x0,y0,w):
        import math
        s.lon0,s.lat1=lon0,lat1;s.x0,s.y0,s.w=x0,y0,w
        s.kx=w/(lon1-lon0);s.ky=s.kx*111/93.5;s.h=(lat1-lat0)*s.ky;s.lon1,s.lat0=lon1,lat0
    def p(s,lon,lat): return (s.x0+(lon-s.lon0)*s.kx, s.y0+(s.lat1-lat)*s.ky)
    def base(s,cid='clp'):
        o=f'<clipPath id="{cid}"><rect x="{s.x0}" y="{s.y0}" width="{s.w}" height="{s.h}"/></clipPath>'
        o+=f'<g clip-path="url(#{cid})">'
        o+=f'<rect x="{s.x0}" y="{s.y0}" width="{s.w}" height="{s.h}" fill="{WATER}"/>'
        pts=[s.p(*c) for c in COAST]
        d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f' L{s.x0+s.w+50},{s.y0-50} L{s.x0+s.w+50},{s.y0+s.h+50} L{s.x0-50},{s.y0+s.h+50} L{pts[0][0]:.1f},{pts[0][1]:.1f} z'
        o+=f'<path d="{d}" fill="{LAND}" stroke="{WATERD}" stroke-width="1"/>'
        for line in (JORDAN_UP,JORDAN):
            o+='<path d="M'+' L'.join('%.1f,%.1f'%s.p(*c) for c in line)+f'" fill="none" stroke="{WATERD}" stroke-width="2.5"/>'
        o+='<path d="M'+' L'.join('%.1f,%.1f'%s.p(*c) for c in DEAD)+f' z" fill="{WATER}" stroke="{WATERD}" stroke-width="1"/>'
        kx,ky=s.p(35.59,32.81);o+=f'<ellipse cx="{kx:.1f}" cy="{ky:.1f}" rx="{0.065*s.kx:.1f}" ry="{0.095*s.ky:.1f}" fill="{WATER}" stroke="{WATERD}" stroke-width="1"/>'
        o+='</g>'+f'<rect x="{s.x0}" y="{s.y0}" width="{s.w}" height="{s.h}" fill="none" stroke="{NAVY}" stroke-width="1"/>'
        return o
    def city(s,lon,lat,name,dx=0,dy=-8,size=11,col=NAVY,r=3.5,anchor='middle',w=700,approx=False):
        x,y=s.p(lon,lat)
        f='#fff' if approx else col
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{col}" stroke-width="1.3"/>'+T(x+dx,y+dy,name,size,col,w,anchor=anchor,extra='paint-order="stroke" stroke="#fff" stroke-width="2.5"')
    def text(s,lon,lat,name,size=11,col='#555',w=400,extra=''):
        x,y=s.p(lon,lat);return T(x,y,name,size,col,w,extra=extra)
