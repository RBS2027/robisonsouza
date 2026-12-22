// Redireciona qualquer acesso pelo domínio *.pages.dev para o domínio oficial (301).
const OFICIAL = "https://robisonsouza.com.br";

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname.endsWith(".pages.dev")) {
    return new Response(null, { status: 301, headers: { Location: OFICIAL + url.pathname + url.search } });
  }
  return context.next();
}
