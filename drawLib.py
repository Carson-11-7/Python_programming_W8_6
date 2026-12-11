from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def drawSquare(dwg: Drawing, left: int, top: int, sideLength: int, color: str, strokeColor: str) -> None:
    dwg.add(Rect(insert=(left, top), size=(sideLength, sideLength), fill=color, stroke=strokeColor))
    return None


def drawCircle(dwg: Drawing, centerX: int, centerY: int, radius: int, color: str, stroke: str) -> None:
    dwg.add(Circle(center=(centerX, centerY), r=radius, fill=color, stroke=stroke))
    return None


def saveSvg(dwg: Drawing, filename: str) -> None:
    dwg.filename = filename
    dwg.save(pretty=True, indent=2)
    return None
