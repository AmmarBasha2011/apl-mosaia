# مكتبة mosaia للغة APL

مكتبة mosaia للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mosaia`.

## التثبيت

```
عمار مكتبة تحميل mosaia
```

أو من داخل مشروعك:

```apl
استورد mosaia
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mosaia`، فلازم تكون متسطبة:

```
pip install mosaia
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 113، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موسيا_أساس_ابي_أساس_API` | `mosaia.base_api.BaseAPI` | دالة |
| `موسيا_أساس_ابي_أساس_API_أغلق` | `mosaia.base_api.BaseAPI.close` | دالة |
| `موسيا_أساس_ابي_أساس_API_احذف` | `mosaia.base_api.BaseAPI.delete` | دالة |
| `موسيا_أساس_ابي_أساس_API_بوت` | `mosaia.base_api.BaseAPI.put` | دالة |
| `موسيا_أساس_ابي_أساس_API_بوست` | `mosaia.base_api.BaseAPI.post` | دالة |
| `موسيا_أساس_ابي_أساس_API_جلب` | `mosaia.base_api.BaseAPI.get` | دالة |
| `موسيا_أنواع_API_ريسبونس` | `mosaia.types.APIResponse` | دالة |
| `موسيا_أنواع_O_اوث_إعداد` | `mosaia.types.OAuthConfig` | دالة |
| `موسيا_أنواع_O_اوث_توكين_ريسبونس` | `mosaia.types.OAuthTokenResponse` | دالة |
| `موسيا_أنواع_O_اوث_خطأ_ريسبونس` | `mosaia.types.OAuthErrorResponse` | دالة |
| `موسيا_أنواع_اب_ينتيرفاك` | `mosaia.types.AppInterface` | دالة |
| `موسيا_أنواع_اجينت_ينتيرفاك` | `mosaia.types.AgentInterface` | دالة |
| `موسيا_أنواع_اوث_نوع` | `mosaia.types.AuthType` | دالة |
| `موسيا_أنواع_باتش_API_ريسبونس` | `mosaia.types.BatchAPIResponse` | دالة |
| `موسيا_أنواع_باجينج_ينتيرفاك` | `mosaia.types.PagingInterface` | دالة |
| `موسيا_أنواع_تشات_كومبليتيون_ريسبونس` | `mosaia.types.ChatCompletionResponse` | دالة |
| `موسيا_أنواع_تشات_كومبليتيون_ريكويست` | `mosaia.types.ChatCompletionRequest` | دالة |
| `موسيا_أنواع_تشات_ميساج` | `mosaia.types.ChatMessage` | دالة |
| `موسيا_أنواع_تول_ينتيرفاك` | `mosaia.types.ToolInterface` | دالة |
| `موسيا_أنواع_جرانت_نوع` | `mosaia.types.GrantType` | دالة |
| `موسيا_أنواع_خطأ_ريسبونس` | `mosaia.types.ErrorResponse` | دالة |
| `موسيا_أنواع_سيسيون_ينتيرفاك` | `mosaia.types.SessionInterface` | دالة |
| `موسيا_أنواع_كويري_بارامس` | `mosaia.types.QueryParams` | دالة |
| `موسيا_أنواع_موسيا_إعداد` | `mosaia.types.MosaiaConfig` | دالة |
| `موسيا_أنواع_ورجانيزاتيون_ينتيرفاك` | `mosaia.types.OrganizationInterface` | دالة |
| `موسيا_أنواع_وسير_ينتيرفاك` | `mosaia.types.UserInterface` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير` | `mosaia.config.ConfigurationManager` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_جلب_إعداد` | `mosaia.config.ConfigurationManager.get_config` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_جلب_ينستانك` | `mosaia.config.ConfigurationManager.get_instance` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_حدّث_إعداد` | `mosaia.config.ConfigurationManager.update_config` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_ريسيت` | `mosaia.config.ConfigurationManager.reset` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_ضبط_إعداد` | `mosaia.config.ConfigurationManager.set_config` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_ينيتياليز` | `mosaia.config.ConfigurationManager.initialize` | دالة |
| `موسيا_إعداد_كونفيجوراتيون_ماناجير_ينيتياليز_فروم_ينف` | `mosaia.config.ConfigurationManager.initialize_from_env` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث` | `mosaia.auth.auth.MosaiaAuth` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث_ريفريش` | `mosaia.auth.auth.MosaiaAuth.refresh` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث_ريفريش_توكين` | `mosaia.auth.auth.MosaiaAuth.refresh_token` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث_ريفريش_وث_توكين` | `mosaia.auth.auth.MosaiaAuth.refresh_oauth_token` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث_سيجن_اوت` | `mosaia.auth.auth.MosaiaAuth.sign_out` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث_سيجن_ين_ويث_باسورد` | `mosaia.auth.auth.MosaiaAuth.sign_in_with_password` | دالة |
| `موسيا_اوث_اوث_موسيا_اوث_سيجن_ين_ويث_كلينت` | `mosaia.auth.auth.MosaiaAuth.sign_in_with_client` | دالة |
| `موسيا_اوث_وث_O_اوث` | `mosaia.auth.oauth.OAuth` | دالة |
| `موسيا_اوث_وث_O_اوث_اوثينتيكات_ويث_كود_اند_فيريفير` | `mosaia.auth.oauth.OAuth.authenticate_with_code_and_verifier` | دالة |
| `موسيا_اوث_وث_O_اوث_جلب_اوثوريزاتيون_ورل_اند_كود_فيريفير` | `mosaia.auth.oauth.OAuth.get_authorization_url_and_code_verifier` | دالة |
| `موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس` | `mosaia.functions.base_functions.BaseFunctions` | دالة |
| `موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_إنشاء` | `mosaia.functions.base_functions.BaseFunctions.create` | دالة |
| `موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_احذف` | `mosaia.functions.base_functions.BaseFunctions.delete` | دالة |
| `موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_جلب` | `mosaia.functions.base_functions.BaseFunctions.get` | دالة |
| `موسيا_فونكتيونس_أساس_فونكتيونس_أساس_فونكتيونس_حدّث` | `mosaia.functions.base_functions.BaseFunctions.update` | دالة |
| `موسيا_فونكتيونس_تشات_تشات` | `mosaia.functions.chat.Chat` | دالة |
| `موسيا_فونكتيونس_كومبليتيونس_كومبليتيونس` | `mosaia.functions.completions.Completions` | دالة |
| `موسيا_فونكتيونس_كومبليتيونس_كومبليتيونس_إنشاء` | `mosaia.functions.completions.Completions.create` | دالة |
| `موسيا_كلينت_موسيا_كلينت` | `mosaia.client.MosaiaClient` | دالة |
| `موسيا_كلينت_موسيا_كلينت_سيسيون` | `mosaia.client.MosaiaClient.session` | دالة |
| `موسيا_كلينت_موسيا_كلينت_وث` | `mosaia.client.MosaiaClient.oauth` | دالة |
| `موسيا_كوليكتيونس_أساس_كوليكتيون_أساس_كوليكتيون` | `mosaia.collections.base_collection.BaseCollection` | دالة |
| `موسيا_كوليكتيونس_أساس_كوليكتيون_أساس_كوليكتيون_إنشاء` | `mosaia.collections.base_collection.BaseCollection.create` | دالة |
| `موسيا_كوليكتيونس_أساس_كوليكتيون_أساس_كوليكتيون_جلب` | `mosaia.collections.base_collection.BaseCollection.get` | دالة |
| `موسيا_كوليكتيونس_اب_بوتس_اب_بوتس` | `mosaia.collections.app_bots.AppBots` | دالة |
| `موسيا_كوليكتيونس_ابس_ابس` | `mosaia.collections.apps.Apps` | دالة |
| `موسيا_كوليكتيونس_اجينت_جراوبس_اجينت_جراوبس` | `mosaia.collections.agent_groups.AgentGroups` | دالة |
| `موسيا_كوليكتيونس_اجينتس_اجينتس` | `mosaia.collections.agents.Agents` | دالة |
| `موسيا_كوليكتيونس_تولس_تولس` | `mosaia.collections.tools.Tools` | دالة |
| `موسيا_كوليكتيونس_كلينتس_كلينتس` | `mosaia.collections.clients.Clients` | دالة |
| `موسيا_كوليكتيونس_موديلس_موديلس` | `mosaia.collections.models.Models` | دالة |
| `موسيا_كوليكتيونس_ورج_وسيرس_ورج_وسيرس` | `mosaia.collections.org_users.OrgUsers` | دالة |
| `موسيا_كوليكتيونس_ورجانيزاتيونس_ورجانيزاتيونس` | `mosaia.collections.organizations.Organizations` | دالة |
| `موسيا_كوليكتيونس_وسيرس_وسيرس` | `mosaia.collections.users.Users` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل` | `mosaia.models.base.BaseModel` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_إلى_ابي_بيلود` | `mosaia.models.base.BaseModel.to_api_payload` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_إلى_جسون` | `mosaia.models.base.BaseModel.to_json` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_احذف` | `mosaia.models.base.BaseModel.delete` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_جلب_وري` | `mosaia.models.base.BaseModel.get_uri` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_جلب_يد` | `mosaia.models.base.BaseModel.get_id` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_حدّث` | `mosaia.models.base.BaseModel.update` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_ساف` | `mosaia.models.base.BaseModel.save` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_هل_اكتيف` | `mosaia.models.base.BaseModel.is_active` | دالة |
| `موسيا_موديلس_أساس_أساس_موديل_يملك_يد` | `mosaia.models.base.BaseModel.has_id` | دالة |
| `موسيا_موديلس_اب_اب` | `mosaia.models.app.App` | دالة |
| `موسيا_موديلس_اب_بوت_اب_بوت` | `mosaia.models.app_bot.AppBot` | دالة |
| `موسيا_موديلس_اجينت_اجينت` | `mosaia.models.agent.Agent` | دالة |
| `موسيا_موديلس_اجينت_اجينت_وبلود_يماج` | `mosaia.models.agent.Agent.upload_image` | دالة |
| `موسيا_موديلس_اجينت_جمّع_اجينت_جمّع` | `mosaia.models.agent_group.AgentGroup` | دالة |
| `موسيا_موديلس_اجينت_جمّع_اجينت_جمّع_وبلود_يماج` | `mosaia.models.agent_group.AgentGroup.upload_image` | دالة |
| `موسيا_موديلس_تول_تول` | `mosaia.models.tool.Tool` | دالة |
| `موسيا_موديلس_سيسيون_سيسيون` | `mosaia.models.session.Session` | دالة |
| `موسيا_موديلس_كلينت_كلينت` | `mosaia.models.client.Client` | دالة |
| `موسيا_موديلس_موديل_موديل` | `mosaia.models.model.Model` | دالة |
| `موسيا_موديلس_ورج_وسير_ورج_وسير` | `mosaia.models.org_user.OrgUser` | دالة |
| `موسيا_موديلس_ورج_وسير_ورج_وسير_ديسابل` | `mosaia.models.org_user.OrgUser.disable` | دالة |
| `موسيا_موديلس_ورج_وسير_ورج_وسير_سيسيون` | `mosaia.models.org_user.OrgUser.session` | دالة |
| `موسيا_موديلس_ورجانيزاتيون_ورجانيزاتيون` | `mosaia.models.organization.Organization` | دالة |
| `موسيا_موديلس_ورجانيزاتيون_ورجانيزاتيون_وبلود_بروفيل_يماج` | `mosaia.models.organization.Organization.upload_profile_image` | دالة |
| `موسيا_موديلس_وسير_وسير` | `mosaia.models.user.User` | دالة |
| `موسيا_موديلس_وسير_وسير_وبلود_بروفيل_يماج` | `mosaia.models.user.User.upload_profile_image` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت` | `mosaia.utils.api_client.APIClient` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت_أغلق` | `mosaia.utils.api_client.APIClient.close` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت_احذف` | `mosaia.utils.api_client.APIClient.delete` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت_بوت` | `mosaia.utils.api_client.APIClient.put` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت_بوست` | `mosaia.utils.api_client.APIClient.post` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت_بوست_مولتيبارت` | `mosaia.utils.api_client.APIClient.post_multipart` | دالة |
| `موسيا_وتيلس_ابي_كلينت_API_كلينت_جلب` | `mosaia.utils.api_client.APIClient.get` | دالة |
| `موسيا_وتيلس_ابي_كلينت_ريكويست_خيارات` | `mosaia.utils.api_client.RequestOptions` | دالة |
| `موسيا_وتيلس_هيلبيرس_بارس_خطأ` | `mosaia.utils.helpers.parse_error` | دالة |
| `موسيا_وتيلس_هيلبيرس_سوكسيس` | `mosaia.utils.helpers.success` | دالة |
| `موسيا_وتيلس_هيلبيرس_سوكسيس_ريسبونس` | `mosaia.utils.helpers.SuccessResponse` | دالة |
| `موسيا_وتيلس_هيلبيرس_سيرفير_خطأ_إلى_نص` | `mosaia.utils.helpers.server_error_to_string` | دالة |
| `موسيا_وتيلس_هيلبيرس_فيلور` | `mosaia.utils.helpers.failure` | دالة |
| `موسيا_وتيلس_هيلبيرس_فيلور_ريسبونس` | `mosaia.utils.helpers.FailureResponse` | دالة |
| `موسيا_وتيلس_هيلبيرس_كويري_جينيراتور` | `mosaia.utils.helpers.query_generator` | دالة |
| `موسيا_وتيلس_هيلبيرس_هل_تيميستامب_منتهي` | `mosaia.utils.helpers.is_timestamp_expired` | دالة |
| `موسيا_وتيلس_هيلبيرس_هل_سدك_خطأ` | `mosaia.utils.helpers.is_sdk_error` | دالة |
| `موسيا_وتيلس_هيلبيرس_هل_فاليد_وبجيكت_يد` | `mosaia.utils.helpers.is_valid_object_id` | دالة |
| `موسيا_أنواع_اوث_نوع_API_KEY` | `mosaia.types.AuthType.API_KEY` | ثابت |
| `موسيا_أنواع_اوث_نوع_وث2` | `mosaia.types.AuthType.OAUTH2` | ثابت |
| `موسيا_أنواع_جرانت_نوع_اوثوريزاتيون_CODE` | `mosaia.types.GrantType.AUTHORIZATION_CODE` | ثابت |
| `موسيا_أنواع_جرانت_نوع_ريفريش_TOKEN` | `mosaia.types.GrantType.REFRESH_TOKEN` | ثابت |
| `موسيا_أنواع_جرانت_نوع_كلينت_كريدينتيالس` | `mosaia.types.GrantType.CLIENT_CREDENTIALS` | ثابت |
| `موسيا_موديلس_ورج_وسير_TYPE_تشيكينج` | `mosaia.models.org_user.TYPE_CHECKING` | ثابت |
