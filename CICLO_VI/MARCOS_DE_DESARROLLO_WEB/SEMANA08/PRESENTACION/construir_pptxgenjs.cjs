#!/usr/bin/env node
/** Reconstrucción editable con PptxGenJS, generador de la PPTX PF1 funcional. */
const fs = require('fs');
const path = require('path');
const modulePath = process.env.VETERINARIA_PPTXGENJS || '/tmp/veterinaria-pptxgenjs/node_modules/pptxgenjs';
const PptxGenJS = require(modulePath);
const root = __dirname;
const course = path.resolve(root, '../..');
const model = JSON.parse(fs.readFileSync(path.join(root, 'COMPATIBILIDAD/MODELO_EDITABLE.json'), 'utf8'));
const pngMap = JSON.parse(fs.readFileSync(path.join(root, 'COMPATIBILIDAD/MAPA_PNG.json'), 'utf8'));
const pptx = new PptxGenJS();
pptx.defineLayout({name:'VETERINARIA_16_9', width:model.width, height:model.height});
pptx.layout = 'VETERINARIA_16_9';
pptx.author = 'Equipo del proyecto Veterinaria Chumpitaz';
pptx.subject = 'Modelado UML e implementación de una plataforma web veterinaria';
pptx.title = 'Plataforma web para la Veterinaria Chumpitaz';
pptx.company = 'Universidad Tecnológica del Perú';
pptx.lang = 'es-PE';
pptx.theme = {headFontFace:'Liberation Sans', bodyFontFace:'Liberation Sans', lang:'es-PE'};

for (const spec of model.diapositivas) {
  const slide = pptx.addSlide();
  slide.background = {color:spec.fondo};
  slide.addNotes(spec.notas);
  for (const obj of spec.objetos) {
    const position = {x:obj.x, y:obj.y, w:obj.w, h:obj.h, objectName:obj.name};
    if (obj.tipo === 'imagen') {
      // El recorte nativo srcRect se aplica al empaquetar en la plantilla PF1.
      slide.addImage({...position, path:path.join(course, pngMap[obj.archivo] || obj.archivo),
        altText:obj.name});
    } else if (obj.tipo === 'forma') {
      slide.addShape(pptx.ShapeType[obj.forma], {
        ...position,
        rectRadius:obj.radius || 0,
        fill:obj.fill ? {color:obj.fill} : {color:'FFFFFF', transparency:100},
        line:obj.line ? {color:obj.line, width:obj.lineWidth} : {color:'FFFFFF', transparency:100, width:0},
      });
    } else if (obj.tipo === 'texto') {
      const first = obj.parrafos[0];
      const runs = obj.parrafos.map((p, i) => ({text:p.text, options:{
        fontFace:p.font, fontSize:p.size, bold:p.bold, color:p.color,
        align:p.align === 2 ? 'center' : p.align === 3 ? 'right' : 'left',
        paraSpaceAfter:p.spacingAfter, lineSpacingMultiple:p.lineSpacing,
        breakLine:i < obj.parrafos.length-1,
      }}));
      slide.addText(runs, {
        ...position, fontFace:first.font, fontSize:first.size, color:first.color,
        margin:obj.margin, valign:obj.valign === 3 ? 'middle' : obj.valign === 4 ? 'bottom' : 'top',
        align:first.align === 2 ? 'center' : first.align === 3 ? 'right' : 'left',
        paraSpaceAfter:first.spacingAfter, lineSpacingMultiple:first.lineSpacing,
        isTextBox:true, wrap:true,
      });
    } else {
      throw new Error('Objeto desconocido: '+obj.tipo);
    }
  }
}

pptx.writeFile({fileName:path.join(root, 'COMPATIBILIDAD/Base_PptxGenJS.pptx'), compression:true})
  .then(() => process.stdout.write('PptxGenJS: 18 diapositivas editables reconstruidas.\n'));
