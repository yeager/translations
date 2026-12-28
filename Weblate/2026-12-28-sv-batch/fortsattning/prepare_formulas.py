import polib,json,pathlib
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/curvemole/messages-gettext/source.po'))
replacements={
1032:[('B is the Beta function.','B är betafunktionen.')],
1033:[],
1034:[],
1035:[('(center is the mode)','(center är typvärdet)')],
1036:[('for x < center, fwhm_right otherwise; G_w, L_w have unit area and FWHM w.','för x < center, annars fwhm_right. G_w och L_w har enhetsarea och halvvärdesbredden w.')],
1037:[('for x < center, fwhm_right otherwise; G_w has unit area and FWHM w.','för x < center, annars fwhm_right. G_w har enhetsarea och halvvärdesbredden w.')],
1038:[('for x < center, fwhm_right otherwise; L_w has unit area and FWHM w.','för x < center, annars fwhm_right. L_w har enhetsarea och halvvärdesbredden w.')],
1039:[('Evaluated with the scaled complementary error function erfcx for stability.','Beräknas med den skalade komplementära felfunktionen erfcx för stabilitet.')],
1040:[('phi and Phi are the standard normal density and distribution.','phi och Phi är standardnormalfördelningens täthets- och fördelningsfunktioner.')],
1041:[('N is computed numerically so that the area is exact.','N beräknas numeriskt så att arean blir exakt.')],
1042:[('N is computed numerically so that the area is exact.','N beräknas numeriskt så att arean blir exakt.')],
1043:[('where 1 + (x-center)/d > 0, else 0','där 1 + (x-center)/d > 0, annars 0')],
1044:[('(tail towards higher x)','(svans mot högre x)')],
1045:[],
1046:[('G: unit-area Gaussian (center, sigma); T: unit-area Gaussian convolved with exp((x-center)/tail_slope) towards lower x.','G: gaussfunktion med enhetsarea (center, sigma). T: gaussfunktion med enhetsarea konvolverad med exp((x-center)/tail_slope) mot lägre x.')],
1047:[('for t = x - t0 > 0, else 0','för t = x - t0 > 0, annars 0')],
1048:[('for T > 0, else 0','för T > 0, annars 0'),('x is the absolute temperature in K.','x är den absoluta temperaturen i K.')],
1049:[('for x > x0, else 0','för x > x0, annars 0')],
1050:[('for x > x0, else 0','för x > x0, annars 0')],
1051:[('x in nm','x i nm'),('(Wien peak)','(Wien-topp)')],
1052:[('x in cm^-1','x i cm^-1')]
}
replacements.update({
2139:[('G_sigma and L_gamma are unit-area Gaussian and Lorentzian profiles; * denotes convolution.','G_sigma och L_gamma är gauss- och lorentzprofiler med enhetsarea. * betecknar faltning.')],
2140:[('G_sigma and L_gamma have unit area.','G_sigma och L_gamma har enhetsarea.')],
2141:[('Natural cubic spline through the nodes (x_i, y_i); two nodes use linear interpolation.','Naturlig kubisk spline genom noderna (x_i, y_i). Två noder använder linjär interpolation.')],
2142:[('b(x) is the stored automatic background, linearly interpolated between its points.','b(x) är den lagrade automatiska bakgrunden, linjärt interpolerad mellan sina punkter.')]
})
out={}
for i,rs in replacements.items():
 t=src[i].msgid
 for a,b in rs:
  assert a in t,(i,a)
  t=t.replace(a,b)
 out[str(i)]=t
json.dump(out,open(D/'core-formulas.json','w'),ensure_ascii=False,indent=2)
