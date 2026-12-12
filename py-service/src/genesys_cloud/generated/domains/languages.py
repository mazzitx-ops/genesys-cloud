"""AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.

Domain: Languages (languages) — 8 operations.
Generated from gc-swagger/categories/*.json via `gc-swagger/scripts/generate_py.py`.
"""

from __future__ import annotations

import typing as _t

from ...core.client import AsyncGenesysHttpClient, GenesysHttpClient
from .. import schemas as _schemas

class LanguagesApi:
    """Synchronous Languages API (8 operations)."""

    def __init__(self, http: GenesysHttpClient) -> None:
        self._http = http

    def get_languages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LanguageEntityListing:
        """Get the list of supported languages. (Deprecated)

        GET /api/v2/languages
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:manage
        Query params: pageSize, pageNumber, sortOrder, name
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languages',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def post_languages(
        self,
        *,
        body: _schemas.Language | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Create Language (Deprecated)

        POST /api/v2/languages
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languages
        """
        return self._http.request(
            method='POST',
            path='/api/v2/languages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    def get_languages_translations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableTranslations:
        """Get all available languages for translation

        GET /api/v2/languages/translations
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languages/translations',
            headers=headers,
            timeout=timeout,
        )

    def get_languages_translations_builtin(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get the builtin translation for a language

        GET /api/v2/languages/translations/builtin
        OAuth Scopes: users, users:readonly
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-builtin
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languages/translations/builtin',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_languages_translations_organization(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get effective translation for an organization by language

        GET /api/v2/languages/translations/organization
        OAuth Scopes: users, users:readonly
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-organization
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languages/translations/organization',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    def get_languages_translations_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get effective language translation for a user

        GET /api/v2/languages/translations/users/{userId}
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-users--userId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languages/translations/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    def get_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Get Language (Deprecated)

        GET /api/v2/languages/{languageId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages--languageId-
        """
        return self._http.request(
            method='GET',
            path='/api/v2/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    def delete_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete Language (Deprecated)

        DELETE /api/v2/languages/{languageId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languages--languageId-
        """
        return self._http.request(
            method='DELETE',
            path='/api/v2/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

class AsyncLanguagesApi:
    """Asynchronous Languages API (8 operations)."""

    def __init__(self, http: AsyncGenesysHttpClient) -> None:
        self._http = http

    async def get_languages(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.LanguageEntityListing:
        """Get the list of supported languages. (Deprecated)

        GET /api/v2/languages
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:manage
        Query params: pageSize, pageNumber, sortOrder, name
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languages',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def post_languages(
        self,
        *,
        body: _schemas.Language | _t.Mapping[str, _t.Any],
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Create Language (Deprecated)

        POST /api/v2/languages
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#post-api-v2-languages
        """
        return await self._http.request(
            method='POST',
            path='/api/v2/languages',
            body=body,
            headers=headers,
            timeout=timeout,
        )

    async def get_languages_translations(
        self,
        *,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.AvailableTranslations:
        """Get all available languages for translation

        GET /api/v2/languages/translations
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languages/translations',
            headers=headers,
            timeout=timeout,
        )

    async def get_languages_translations_builtin(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get the builtin translation for a language

        GET /api/v2/languages/translations/builtin
        OAuth Scopes: users, users:readonly
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-builtin
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languages/translations/builtin',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_languages_translations_organization(
        self,
        *,
        query: _t.Mapping[str, _t.Any] | None = None,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get effective translation for an organization by language

        GET /api/v2/languages/translations/organization
        OAuth Scopes: users, users:readonly
        Query params: language
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-organization
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languages/translations/organization',
            query=query,
            headers=headers,
            timeout=timeout,
        )

    async def get_languages_translations_user(
        self,
        *,
        user_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> dict[str, dict[str, _t.Any]]:
        """Get effective language translation for a user

        GET /api/v2/languages/translations/users/{userId}
        OAuth Scopes: users, users:readonly
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages-translations-users--userId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languages/translations/users/{userId}',
            path_params={'userId': user_id},
            headers=headers,
            timeout=timeout,
        )

    async def get_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _schemas.Language:
        """Get Language (Deprecated)

        GET /api/v2/languages/{languageId}
        OAuth Scopes: routing, routing:readonly
        Permissions (ANY): routing:skill:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#get-api-v2-languages--languageId-
        """
        return await self._http.request(
            method='GET',
            path='/api/v2/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

    async def delete_language(
        self,
        *,
        language_id: str,
        headers: _t.Mapping[str, str | None] | None = None,
        timeout: float | None = None,
    ) -> _t.Any:
        """Delete Language (Deprecated)

        DELETE /api/v2/languages/{languageId}
        OAuth Scopes: routing
        Permissions (ANY): routing:skill:manage
        DEPRECATED: This endpoint is marked deprecated in the Genesys Cloud spec.
        Docs: https://developer.genesys.cloud/devapps/api-explorer#delete-api-v2-languages--languageId-
        """
        return await self._http.request(
            method='DELETE',
            path='/api/v2/languages/{languageId}',
            path_params={'languageId': language_id},
            headers=headers,
            timeout=timeout,
        )

__all__ = ['LanguagesApi', 'AsyncLanguagesApi']
