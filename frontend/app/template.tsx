/**
 * Se vuelve a montar en cada navegación (App Router). Sin View Transitions: capturaban la página entera
 * durante la animación (no se podía hacer clic) y deformaban el contenido al cambiar de altura.
 * La banda de cabecera aparece al instante; solo el contenido de debajo se funde (ver .page-in en globals.css).
 */
export default function Template({ children }: { children: React.ReactNode }) {
  return <div className="page-in">{children}</div>;
}
