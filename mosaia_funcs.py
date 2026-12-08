"""مولّد تلقائياً — مكتبة mosaia لـ APL.

مكتبة mosaia للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mosaia، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOSAIA_FUNCS = {
    "موسيا_أساس_ابي_أساس_API": "mosaia.base_api.BaseAPI",
    "موسيا_أساس_ابي_أساس_API_أغلق": "mosaia.base_api.BaseAPI.close",
    "موسيا_أساس_ابي_أساس_API_احذف": "mosaia.base_api.BaseAPI.delete",
    "موسيا_أساس_ابي_أساس_API_بوت": "mosaia.base_api.BaseAPI.put",
    "موسيا_أساس_ابي_أساس_API_بوست": "mosaia.base_api.BaseAPI.post",
    "موسيا_أساس_ابي_أساس_API_جلب": "mosaia.base_api.BaseAPI.get",
    "موسيا_أنواع_API_ريسبونس": "mosaia.types.APIResponse",
    "موسيا_أنواع_O_اوث_إعداد": "mosaia.types.OAuthConfig",
    "موسيا_أنواع_O_اوث_توكين_ريسبونس": "mosaia.types.OAuthTokenResponse",
    "موسيا_أنواع_O_اوث_خطأ_ريسبونس": "mosaia.types.OAuthErrorResponse",
    "موسيا_أنواع_اب_ينتيرفاك": "mosaia.types.AppInterface",
    "موسيا_أنواع_اجينت_ينتيرفاك": "mosaia.types.AgentInterface",
    "موسيا_أنواع_اوث_نوع": "mosaia.types.AuthType",
    "موسيا_أنواع_باتش_API_ريسبونس": "mosaia.types.BatchAPIResponse",
    "موسيا_أنواع_باجينج_ينتيرفاك": "mosaia.types.PagingInterface",
    "موسيا_أنواع_تشات_كومبليتيون_ريسبونس": "mosaia.types.ChatCompletionResponse",
    "موسيا_أنواع_تشات_كومبليتيون_ريكويست": "mosaia.types.ChatCompletionRequest",
    "موسيا_أنواع_تشات_ميساج": "mosaia.types.ChatMessage",
    "موسيا_أنواع_تول_ينتيرفاك": "mosaia.types.ToolInterface",
    "موسيا_أنواع_جرانت_نوع": "mosaia.types.GrantType",
    "موسيا_أنواع_خطأ_ريسبونس": "mosaia.types.ErrorResponse",
    "موسيا_أنواع_سيسيون_ينتيرفاك": "mosaia.types.SessionInterface",
    "موسيا_أنواع_كويري_بارامس": "mosaia.types.QueryParams",
    "موسيا_أنواع_موسيا_إعداد": "mosaia.types.MosaiaConfig",
    "موسيا_أنواع_ورجانيزاتيون_ينتيرفاك": "mosaia.types.OrganizationInterface",
    "موسيا_أنواع_وسير_ينتيرفاك": "mosaia.types.UserInterface",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير": "mosaia.config.ConfigurationManager",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_جلب_إعداد": "mosaia.config.ConfigurationManager.get_config",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_جلب_ينستانك": "mosaia.config.ConfigurationManager.get_instance",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_حدّث_إعداد": "mosaia.config.ConfigurationManager.update_config",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_ريسيت": "mosaia.config.ConfigurationManager.reset",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_ضبط_إعداد": "mosaia.config.ConfigurationManager.set_config",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_ينيتياليز": "mosaia.config.ConfigurationManager.initialize",
    "موسيا_إعداد_كونفيجوراتيون_ماناجير_ينيتياليز_فروم_ينف": "mosaia.config.ConfigurationManager.initialize_from_env",
    "موسيا_اوث_اوث_موسيا_اوث": "mosaia.auth.auth.MosaiaAuth",
    "موسيا_اوث_اوث_موسيا_اوث_ريفريش": "mosaia.auth.auth.MosaiaAuth.refresh",
    "موسيا_اوث_اوث_موسيا_اوث_ريفريش_توكين": "mosaia.auth.auth.MosaiaAuth.refresh_token",
    "موسيا_اوث_اوث_موسيا_اوث_ريفريش_وث_توكين": "mosaia.auth.auth.MosaiaAuth.refresh_oauth_token",
    "موسيا_اوث_اوث_موسيا_اوث_سيجن_اوت": "mosaia.auth.auth.MosaiaAuth.sign_out",
    "موسيا_اوث_اوث_موسيا_اوث_سيجن_ين_ويث_باسورد": "mosaia.auth.auth.MosaiaAuth.sign_in_with_password",
    "موسيا_اوث_اوث_موسيا_اوث_سيجن_ين_ويث_كلينت": "mosaia.auth.auth.MosaiaAuth.sign_in_with_client",
    "موسيا_اوث_وث_O_اوث": "mosaia.auth.oauth.OAuth",
    "موسيا_اوث_وث_O_اوث_اوثينتيكات_ويث_كود_اند_فيريفير": "mosaia.auth.oauth.OAuth.authenticate_with_code_and_verifier",
    "موسيا_اوث_وث_O_اوث_جلب_اوثوريزاتيون_ورل_اند_كود_فيريفير": "mosaia.auth.oauth.OAuth.get_authorization_url_and_code_verifier",
    "موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس": "mosaia.functions.base_functions.BaseFunctions",
    "موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_إنشاء": "mosaia.functions.base_functions.BaseFunctions.create",
    "موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_احذف": "mosaia.functions.base_functions.BaseFunctions.delete",
    "موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_جلب": "mosaia.functions.base_functions.BaseFunctions.get",
    "موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_حدّث": "mosaia.functions.base_functions.BaseFunctions.update",
    "موسيا_فونكتيونس_تشات_تشات": "mosaia.functions.chat.Chat",
    "موسيا_فونكتيونس_كومبليتيونس_كومبليتيونس": "mosaia.functions.completions.Completions",
    "موسيا_فونكتيونس_كومبليتيونس_كومبليتيونس_إنشاء": "mosaia.functions.completions.Completions.create",
    "موسيا_كلينت_موسيا_كلينت": "mosaia.client.MosaiaClient",
    "موسيا_كلينت_موسيا_كلينت_سيسيون": "mosaia.client.MosaiaClient.session",
    "موسيا_كلينت_موسيا_كلينت_وث": "mosaia.client.MosaiaClient.oauth",
    "موسيا_كوليكتيونس_أساس_كوليكتيون_أساس_كوليكتيون": "mosaia.collections.base_collection.BaseCollection",
    "موسيا_كوليكتيونس_أساس_كوليكتيون_أساس_كوليكتيون_إنشاء": "mosaia.collections.base_collection.BaseCollection.create",
    "موسيا_كوليكتيونس_أساس_كوليكتيون_أساس_كوليكتيون_جلب": "mosaia.collections.base_collection.BaseCollection.get",
    "موسيا_كوليكتيونس_اب_بوتس_اب_بوتس": "mosaia.collections.app_bots.AppBots",
    "موسيا_كوليكتيونس_ابس_ابس": "mosaia.collections.apps.Apps",
    "موسيا_كوليكتيونس_اجينت_جراوبس_اجينت_جراوبس": "mosaia.collections.agent_groups.AgentGroups",
    "موسيا_كوليكتيونس_اجينتس_اجينتس": "mosaia.collections.agents.Agents",
    "موسيا_كوليكتيونس_تولس_تولس": "mosaia.collections.tools.Tools",
    "موسيا_كوليكتيونس_كلينتس_كلينتس": "mosaia.collections.clients.Clients",
    "موسيا_كوليكتيونس_موديلس_موديلس": "mosaia.collections.models.Models",
    "موسيا_كوليكتيونس_ورج_وسيرس_ورج_وسيرس": "mosaia.collections.org_users.OrgUsers",
    "موسيا_كوليكتيونس_ورجانيزاتيونس_ورجانيزاتيونس": "mosaia.collections.organizations.Organizations",
    "موسيا_كوليكتيونس_وسيرس_وسيرس": "mosaia.collections.users.Users",
    "موسيا_موديلس_أساس_أساس_موديل": "mosaia.models.base.BaseModel",
    "موسيا_موديلس_أساس_أساس_موديل_إلى_ابي_بيلود": "mosaia.models.base.BaseModel.to_api_payload",
    "موسيا_موديلس_أساس_أساس_موديل_إلى_جسون": "mosaia.models.base.BaseModel.to_json",
    "موسيا_موديلس_أساس_أساس_موديل_احذف": "mosaia.models.base.BaseModel.delete",
    "موسيا_موديلس_أساس_أساس_موديل_جلب_وري": "mosaia.models.base.BaseModel.get_uri",
    "موسيا_موديلس_أساس_أساس_موديل_جلب_يد": "mosaia.models.base.BaseModel.get_id",
    "موسيا_موديلس_أساس_أساس_موديل_حدّث": "mosaia.models.base.BaseModel.update",
    "موسيا_موديلس_أساس_أساس_موديل_ساف": "mosaia.models.base.BaseModel.save",
    "موسيا_موديلس_أساس_أساس_موديل_هل_اكتيف": "mosaia.models.base.BaseModel.is_active",
    "موسيا_موديلس_أساس_أساس_موديل_يملك_يد": "mosaia.models.base.BaseModel.has_id",
    "موسيا_موديلس_اب_اب": "mosaia.models.app.App",
    "موسيا_موديلس_اب_بوت_اب_بوت": "mosaia.models.app_bot.AppBot",
    "موسيا_موديلس_اجينت_اجينت": "mosaia.models.agent.Agent",
    "موسيا_موديلس_اجينت_اجينت_وبلود_يماج": "mosaia.models.agent.Agent.upload_image",
    "موسيا_موديلس_اجينت_جمّع_اجينت_جمّع": "mosaia.models.agent_group.AgentGroup",
    "موسيا_موديلس_اجينت_جمّع_اجينت_جمّع_وبلود_يماج": "mosaia.models.agent_group.AgentGroup.upload_image",
    "موسيا_موديلس_تول_تول": "mosaia.models.tool.Tool",
    "موسيا_موديلس_سيسيون_سيسيون": "mosaia.models.session.Session",
    "موسيا_موديلس_كلينت_كلينت": "mosaia.models.client.Client",
    "موسيا_موديلس_موديل_موديل": "mosaia.models.model.Model",
    "موسيا_موديلس_ورج_وسير_ورج_وسير": "mosaia.models.org_user.OrgUser",
    "موسيا_موديلس_ورج_وسير_ورج_وسير_ديسابل": "mosaia.models.org_user.OrgUser.disable",
    "موسيا_موديلس_ورج_وسير_ورج_وسير_سيسيون": "mosaia.models.org_user.OrgUser.session",
    "موسيا_موديلس_ورجانيزاتيون_ورجانيزاتيون": "mosaia.models.organization.Organization",
    "موسيا_موديلس_ورجانيزاتيون_ورجانيزاتيون_وبلود_بروفيل_يماج": "mosaia.models.organization.Organization.upload_profile_image",
    "موسيا_موديلس_وسير_وسير": "mosaia.models.user.User",
    "موسيا_موديلس_وسير_وسير_وبلود_بروفيل_يماج": "mosaia.models.user.User.upload_profile_image",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت": "mosaia.utils.api_client.APIClient",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت_أغلق": "mosaia.utils.api_client.APIClient.close",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت_احذف": "mosaia.utils.api_client.APIClient.delete",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت_بوت": "mosaia.utils.api_client.APIClient.put",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت_بوست": "mosaia.utils.api_client.APIClient.post",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت_بوست_مولتيبارت": "mosaia.utils.api_client.APIClient.post_multipart",
    "موسيا_وتيلس_ابي_كلينت_API_كلينت_جلب": "mosaia.utils.api_client.APIClient.get",
    "موسيا_وتيلس_ابي_كلينت_ريكويست_خيارات": "mosaia.utils.api_client.RequestOptions",
    "موسيا_وتيلس_هيلبيرس_بارس_خطأ": "mosaia.utils.helpers.parse_error",
    "موسيا_وتيلس_هيلبيرس_سوكسيس": "mosaia.utils.helpers.success",
    "موسيا_وتيلس_هيلبيرس_سوكسيس_ريسبونس": "mosaia.utils.helpers.SuccessResponse",
    "موسيا_وتيلس_هيلبيرس_سيرفير_خطأ_إلى_نص": "mosaia.utils.helpers.server_error_to_string",
    "موسيا_وتيلس_هيلبيرس_فيلور": "mosaia.utils.helpers.failure",
    "موسيا_وتيلس_هيلبيرس_فيلور_ريسبونس": "mosaia.utils.helpers.FailureResponse",
    "موسيا_وتيلس_هيلبيرس_كويري_جينيراتور": "mosaia.utils.helpers.query_generator",
    "موسيا_وتيلس_هيلبيرس_هل_تيميستامب_منتهي": "mosaia.utils.helpers.is_timestamp_expired",
    "موسيا_وتيلس_هيلبيرس_هل_سدك_خطأ": "mosaia.utils.helpers.is_sdk_error",
    "موسيا_وتيلس_هيلبيرس_هل_فاليد_وبجيكت_يد": "mosaia.utils.helpers.is_valid_object_id",
}

MOSAIA_CONSTS = {
    "موسيا_أنواع_اوث_نوع_API_KEY": "mosaia.types.AuthType.API_KEY",
    "موسيا_أنواع_اوث_نوع_وث2": "mosaia.types.AuthType.OAUTH2",
    "موسيا_أنواع_جرانت_نوع_اوثوريزاتيون_CODE": "mosaia.types.GrantType.AUTHORIZATION_CODE",
    "موسيا_أنواع_جرانت_نوع_ريفريش_TOKEN": "mosaia.types.GrantType.REFRESH_TOKEN",
    "موسيا_أنواع_جرانت_نوع_كلينت_كريدينتيالس": "mosaia.types.GrantType.CLIENT_CREDENTIALS",
    "موسيا_موديلس_ورج_وسير_TYPE_تشيكينج": "mosaia.models.org_user.TYPE_CHECKING",
}

IMPORT_MODULES = ['mosaia', 'mosaia.auth.auth', 'mosaia.auth.oauth', 'mosaia.base_api', 'mosaia.client', 'mosaia.collections.agent_groups', 'mosaia.collections.agents', 'mosaia.collections.app_bots', 'mosaia.collections.apps', 'mosaia.collections.base_collection', 'mosaia.collections.clients', 'mosaia.collections.models', 'mosaia.collections.org_users', 'mosaia.collections.organizations', 'mosaia.collections.tools', 'mosaia.collections.users', 'mosaia.config', 'mosaia.functions.base_functions', 'mosaia.functions.chat', 'mosaia.functions.completions', 'mosaia.models.agent', 'mosaia.models.agent_group', 'mosaia.models.app', 'mosaia.models.app_bot', 'mosaia.models.base', 'mosaia.models.client', 'mosaia.models.model', 'mosaia.models.org_user', 'mosaia.models.organization', 'mosaia.models.session', 'mosaia.models.tool', 'mosaia.models.user', 'mosaia.types', 'mosaia.utils.api_client', 'mosaia.utils.helpers']
IMPORT_CHECK = r"(?<![\w.])(?:mosaia)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOSAIA_HELP = [
    "# mosaia - مكتبة mosaia للغة APL",
]

_MOSAIA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mosaia_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOSAIA_CONSTS:
        return MOSAIA_CONSTS[word]
    if word in MOSAIA_FUNCS:
        return MOSAIA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOSAIA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOSAIA_TOKEN.sub(_mosaia_replace, text)
