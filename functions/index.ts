import { blogLanguageRedirect } from '../src/lib/detect-locale'

export const onRequest: PagesFunction = ({ request }) => blogLanguageRedirect(request)
