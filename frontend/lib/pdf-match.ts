/**
 * ¿Es este fichero el PDF de un documento? Los nombres del corpus siguen el patrón
 * «Doc_006_SRS-SEC-C2L_especificacion…pdf»: el código aparece entre «_» (o espacios) y no
 * debe confundirse con otro que lo contenga (STD-SEC-001 ≠ STD-SEC-001-V2).
 */
export function pdfMatchesDoc(fileName: string, docCode: string): boolean {
  const esc = docCode.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  return new RegExp(`(^|[_\\s])${esc}([_\\s.]|$)`, "i").test(fileName);
}
