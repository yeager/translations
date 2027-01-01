from pathlib import Path
import json
p=Path(__file__).parent
m=json.loads((p/'methods.json').read_text())
o=json.loads((p/'reviewed-overrides.json').read_text())
fixes={
'Absolute tolerance must be a nonnegative finite numeric scalar.':'Den absoluta toleransen måste vara en icke-negativ, ändlig numerisk skalär.',
'Absolute tolerance size does not match initial value.':'Den absoluta toleransens storlek stämmer inte med startvärdets.',
'Absolute tolerance size does not match state size.':'Den absoluta toleransens storlek stämmer inte med tillståndets.',
'Adjoint sensitivities require a SUNDIALS solver.':'Adjungerade känsligheter kräver en SUNDIALS-lösare.',
'Ambiguous optimization option "%s".':'Tvetydigt optimeringsalternativ ”%s”.',
'BVP solver failed to meet the requested tolerance.':'BVP-lösaren kunde inte uppfylla den begärda toleransen.',
'Delay equations require an ODE, linearly implicit, or fully implicit residual solver.':'Fördröjningsekvationer kräver en ODE-lösare, en linjärt implicit lösare eller en helt implicit residualbaserad lösare.',
'Failed to converge in %d iterations.':'Konvergens uppnåddes inte inom %d iterationer.',
'Function tolerance reached.':'Funktionstoleransen har uppnåtts.',
'HiGHS solver could not be initialized.':'HiGHS-lösaren kunde inte initieras.',
'HiGHS solver failed.':'HiGHS-lösaren misslyckades.',
'Integration limits must be numeric scalars or function handles.':'Integrationsgränserna måste vara numeriska skalärer eller funktionsreferenser.',
'Integration limits must be numeric scalars.':'Integrationsgränserna måste vara numeriska skalärer.',
'Interpolation method expected.':'En interpoleringsmetod förväntas.',
'Interpolation method must be a string.':'Interpoleringsmetoden måste vara en sträng.',
'Invalid optimization problem data.':'Ogiltiga data för optimeringsproblemet.',
'LaTeX display equation':'Fristående LaTeX-ekvation',
'Linear equation solver failed.':'Lösaren för linjära ekvationer misslyckades.',
'Linear least squares solver failed.':'Lösaren för linjära minsta kvadratproblem misslyckades.',
'N must be an integer >= 1 or a tolerance in the interval (0, 1).':'N måste vara ett heltal >= 1 eller en tolerans i intervallet (0, 1).',
'Only %d of the %d requested singular values converged. Singular values that did not converge are NaN.':'Endast %d av de %d begärda singularvärdena konvergerade. Singularvärden som inte konvergerade är NaN.',
'Optimization converged.':'Optimeringen konvergerade.',
'Optimization problem expected.':'Ett optimeringsproblem förväntas.',
'Optimization variable dimensions must be positive integers.':'Optimeringsvariablernas dimensioner måste vara positiva heltal.',
'Options must be a scalar structure or optimization options object.':'Alternativen måste anges som en skalär struktur eller ett objekt med optimeringsalternativ.',
"Options must be a tolerance or 'warn' / 'nowarn'.":'Alternativen måste vara en tolerans, ”warn” eller ”nowarn”.',
'PP form is supported for continuous interpolation methods.':'PP-form stöds för kontinuerliga interpoleringsmetoder.',
'Problem solver must be %s.':'Problemlösaren måste vara %s.',
'SUNDIALS KLU linear solver is not available.':'Den linjära SUNDIALS KLU-lösaren är inte tillgänglig.',
'SUNDIALS integration failed.':'SUNDIALS-integrationen misslyckades.',
'SUNDIALS preconditioner requires an iterative linear solver.':'Förkonditioneraren för SUNDIALS kräver en iterativ linjär lösare.',
'Solver name expected.':'Ett lösarnamn förväntas.',
'Solver options object expected.':'Ett objekt med lösaralternativ förväntas.',
'Solver stopped by an output function or plot function.':'Lösaren stoppades av en utdatafunktion eller en plottningsfunktion.',
'Solver stopped prematurely.':'Lösaren stannade i förtid.',
'SolverOptions property cannot be modified when the Solver property is "%s". Set the Solver property to "ode45" and try again.':'Egenskapen SolverOptions kan inte ändras när egenskapen Solver är ”%s”. Ange ”ode45” för Solver och försök igen.',
'Specified solver (%s) is incompatible with specified options (%s). Specify one or the other.':'Den angivna lösaren (%s) är oförenlig med de angivna alternativen (%s). Ange antingen lösaren eller alternativen.',
'Step size tolerance reached.':'Toleransen för steglängden har uppnåtts.',
'Tolerance must be a scalar or a 2-element vector in the range [0, 1].':'Toleransen måste vara en skalär eller en vektor med två element i intervallet [0, 1].',
'Tolerance value must be a nonnegative scalar duration.':'Toleransvärdet måste vara en icke-negativ skalär tidslängd.',
'Unable to initialize the SUNDIALS solver.':'Det går inte att initiera SUNDIALS-lösaren.',
'Unable to retrieve data from the SUNDIALS solver.':'Det går inte att hämta data från SUNDIALS-lösaren.',
'Unknown ODE solver.':'Okänd ODE-lösare.',
'Unknown interpolation method.':'Okänd interpoleringsmetod.',
'Unsupported interpolation method.':'Interpoleringsmetoden stöds inte.',
'Value for optimization variable is missing.':'Värde för optimeringsvariabeln saknas.',
'Vector V expected by native 1-D interpolation engine.':'Den inbyggda motorn för endimensionell interpolering förväntar sig vektorn V.',
'tolerance must be a nonnegative finite scalar.':'toleransen måste vara en icke-negativ, ändlig skalär.',
}
for k,v in fixes.items():
 assert k in m,k
 o[k]=v
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
(p/'solver-followup.json').write_text(json.dumps(fixes,ensure_ascii=False,indent=2)+'\n')
print('Reviewed',len(fixes))
