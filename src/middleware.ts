import { defineMiddleware } from 'astro:middleware'
import { blogLanguageRedirect } from './lib/detect-locale'

export const onRequest = defineMiddleware((context, next) =>
  context.url.pathname === '/' ? blogLanguageRedirect(context.request) : next(),
)
