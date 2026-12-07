"""مولّد تلقائياً — مكتبة letschatty لـ APL.

مكتبة letschatty للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية letschatty، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LETSCHATTY_FUNCS = {
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_تشاتي_ميساج_جسون_تشاتي_ميساج_جسون": "letschatty.models.messages.chatty_messages.base.chatty_message_json.ChattyMessageJson",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_تشاتي_ميساج_جسون_كونتينت": "letschatty.models.messages.chatty_messages.base.chatty_message_json.Content",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج": "letschatty.models.messages.chatty_messages.base.message_base.Message",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_فاليدات_ريفيرال": "letschatty.models.messages.chatty_messages.base.message_base.Message.validate_referral",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_فاليدات_ستاتوس": "letschatty.models.messages.chatty_messages.base.message_base.Message.validate_status",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_فاليدات_سوبتيب": "letschatty.models.messages.chatty_messages.base.message_base.Message.validate_subtype",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_فاليدات_سينت_حسب": "letschatty.models.messages.chatty_messages.base.message_base.Message.validate_sent_by",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_فاليدات_كونتيكست": "letschatty.models.messages.chatty_messages.base.message_base.Message.validate_context",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_فاليدات_كونتيكست_باسيد_عند_سوبتيب": "letschatty.models.messages.chatty_messages.base.message_base.Message.validate_context_based_on_subtype",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_مارك_اس_اقرأ": "letschatty.models.messages.chatty_messages.base.message_base.Message.mark_as_read",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_مارك_اس_ديليفيريد": "letschatty.models.messages.chatty_messages.base.message_base.Message.mark_as_delivered",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_مارك_اس_سينت": "letschatty.models.messages.chatty_messages.base.message_base.Message.mark_as_sent",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_مارك_اس_فيليد": "letschatty.models.messages.chatty_messages.base.message_base.Message.mark_as_failed",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_موديل_فرّغ": "letschatty.models.messages.chatty_messages.base.message_base.Message.model_dump",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_أساس_ميساج_أساس_ميساج_ينسور_وتك": "letschatty.models.messages.chatty_messages.base.message_base.Message.ensure_utc",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_اوديو_اوديو_ميساج": "letschatty.models.messages.chatty_messages.audio.AudioMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_بوتون_بوتون_ميساج": "letschatty.models.messages.chatty_messages.button.ButtonMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_دوكومينت_دوكومينت_ميساج": "letschatty.models.messages.chatty_messages.document.DocumentMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ريكتيون_ريكتيون_ميساج": "letschatty.models.messages.chatty_messages.reaction.ReactionMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_ريفيرال_تشاتي_ريفيرال_تشاتي_ريفيرال": "letschatty.models.messages.chatty_messages.schema.chatty_referal.chatty_referal.ChattyReferral",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_ريفيرال_تشاتي_ريفيرال_تشاتي_ريفيرال_افتراضي": "letschatty.models.messages.chatty_messages.schema.chatty_referal.chatty_referal.ChattyReferral.default",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_ريفيرال_تشاتي_ريفيرال_تشاتي_ريفيرال_فروم_ميتا": "letschatty.models.messages.chatty_messages.schema.chatty_referal.chatty_referal.ChattyReferral.from_meta",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_كونتيكست_تشاتي_كونتيكست_تشاتي_كونتيكست": "letschatty.models.messages.chatty_messages.schema.chatty_context.chatty_context.ChattyContext",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_كونتيكست_تشاتي_كونتيكست_تشاتي_كونتيكست_افتراضي": "letschatty.models.messages.chatty_messages.schema.chatty_context.chatty_context.ChattyContext.default",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_كونتيكست_تشاتي_كونتيكست_تشاتي_كونتيكست_فروم_ميتا": "letschatty.models.messages.chatty_messages.schema.chatty_context.chatty_context.ChattyContext.from_meta",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_كونتيكست_تشاتي_كونتيكست_تشاتي_كونتيكست_موديل_فرّغ": "letschatty.models.messages.chatty_messages.schema.chatty_context.chatty_context.ChattyContext.model_dump",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستيكير_ستيكير_ميساج": "letschatty.models.messages.chatty_messages.sticker.StickerMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_سينترال_نوتيفيكاتيون_سينترال_نوتيفيكاتيون": "letschatty.models.messages.chatty_messages.central_notification.CentralNotification",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_فيديو_فيديو_ميساج": "letschatty.models.messages.chatty_messages.video.VideoMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_كونتاكت_كونتاكت_ميساج": "letschatty.models.messages.chatty_messages.contact.ContactMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_لوكاتيون_لوكاتيون_ميساج": "letschatty.models.messages.chatty_messages.location.LocationMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_نص_نص_ميساج": "letschatty.models.messages.chatty_messages.text.TextMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ونسوبورتيد_ونسوبورتيد_ميساج": "letschatty.models.messages.chatty_messages.unsupported.UnsupportedMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ونكنون_ونكنون_ميساج": "letschatty.models.messages.chatty_messages.unknown.UnknownMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_يماج_يماج_ميساج": "letschatty.models.messages.chatty_messages.image.ImageMessage",
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ينتيراكتيف_ينتيراكتيف_ميساج": "letschatty.models.messages.chatty_messages.interactive.InteractiveMessage",
    "ليتستشاتي_موديلس_ميساجيس_ميساجيس_ريكويست_ميساج_ريكويست_ر_ميساج_كونتيكست": "letschatty.models.messages.messages_request.message_request.rMessageContext",
    "ليتستشاتي_موديلس_ميساجيس_ميساجيس_ريكويست_ميساج_ريكويست_ميساج_ريكويست": "letschatty.models.messages.messages_request.message_request.MessageRequest",
    "ليتستشاتي_موديلس_ميساجيس_ميساجيس_ريكويست_ميساج_ريكويست_ميساجيس_ريكويست": "letschatty.models.messages.messages_request.message_request.MessagesRequest",
    "ليتستشاتي_موديلس_وتيلس_أنواع_تشانيل_أنواع_تشانيل": "letschatty.models.utils.types.channel_types.Channel",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع": "letschatty.models.utils.types.source_types.SourceType",
    "ليتستشاتي_موديلس_وتيلس_أنواع_فون_رقم_فون_رقم": "letschatty.models.utils.types.phone_number.PhoneNumber",
    "ليتستشاتي_موديلس_وتيلس_أنواع_فون_رقم_فون_رقم_فاليدات": "letschatty.models.utils.types.phone_number.PhoneNumber.validate",
    "ليتستشاتي_موديلس_وتيلس_أنواع_كاونتري_كاونتري": "letschatty.models.utils.types.country.Country",
    "ليتستشاتي_موديلس_وتيلس_أنواع_كاونتري_كاونتري_فاليدات": "letschatty.models.utils.types.country.Country.validate",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_سوبتيب": "letschatty.models.utils.types.message_types.MessageSubtype",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع": "letschatty.models.utils.types.message_types.MessageType",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_ستاتوس_أنواع_ستاتوس": "letschatty.models.utils.types.message_status_types.Status",
    "ليتستشاتي_موديلس_وتيلس_أنواع_يدينتيفير_فاليدات_وبجيكت_يد": "letschatty.models.utils.types.identifier.validate_object_id",
    "ليتستشاتي_موديلس_يفينتس_أساس_بوسينيس_لوجيك_يفينت": "letschatty.models.events.base.BusinessLogicEvent",
    "ليتستشاتي_موديلس_يفينتس_أساس_بوسينيس_لوجيك_يفينت_بيانات": "letschatty.models.events.base.BusinessLogicEventData",
    "ليتستشاتي_موديلس_يفينتس_أساس_تشاتي_كلاود_يفينت": "letschatty.models.events.base.ChattyCloudEvent",
    "ليتستشاتي_موديلس_يفينتس_أساس_كلينت_يفينت": "letschatty.models.events.base.ClientEvent",
    "ليتستشاتي_موديلس_يفينتس_أساس_ينتيرنال_يفينت": "letschatty.models.events.base.InternalEvent",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_بيانات": "letschatty.models.events.template.TemplateData",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_سوبتيب": "letschatty.models.events.template.TemplateSubtype",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_يفينت": "letschatty.models.events.template.TemplateEvent",
    "ليتستشاتي_موديلس_يفينتس_جديد_تشات_جديد_تشات_بيانات": "letschatty.models.events.new_chat.NewChatData",
    "ليتستشاتي_موديلس_يفينتس_جديد_تشات_جديد_تشات_يفينت": "letschatty.models.events.new_chat.NewChatEvent",
    "ليتستشاتي_موديلس_يفينتس_سال_سال_بيانات": "letschatty.models.events.sale.SaleData",
    "ليتستشاتي_موديلس_يفينتس_سال_سال_سوبتيب": "letschatty.models.events.sale.SaleSubtype",
    "ليتستشاتي_موديلس_يفينتس_سال_سال_يفينت": "letschatty.models.events.sale.SaleEvent",
    "ليتستشاتي_موديلس_يفينتس_كواليتي_سكورينج_كواليتي_سكور": "letschatty.models.events.quality_scoring.QualityScore",
    "ليتستشاتي_موديلس_يفينتس_كواليتي_سكورينج_كواليتي_سكورينج_بيانات": "letschatty.models.events.quality_scoring.QualityScoringData",
    "ليتستشاتي_موديلس_يفينتس_كواليتي_سكورينج_كواليتي_سكورينج_يفينت": "letschatty.models.events.quality_scoring.QualityScoringEvent",
    "ليتستشاتي_موديلس_يفينتس_كونتاكت_بوينت_CP_سوبتيب": "letschatty.models.events.contact_point.CPSubtype",
    "ليتستشاتي_موديلس_يفينتس_كونتاكت_بوينت_كونتاكت_بوينت_بيانات": "letschatty.models.events.contact_point.ContactPointData",
    "ليتستشاتي_موديلس_يفينتس_كونتاكت_بوينت_كونتاكت_بوينت_يفينت": "letschatty.models.events.contact_point.ContactPointEvent",
    "ليتستشاتي_موديلس_يفينتس_يفينت_أنواع_يفينت_نوع": "letschatty.models.events.event_types.EventType",
}

LETSCHATTY_CONSTS = {
    "ليتستشاتي_موديلس_ميساجيس_تشاتي_ميساجيس_ستشيما_تشاتي_ريفيرال_تشاتي_ريفيرال_TYPE_تشيكينج": "letschatty.models.messages.chatty_messages.schema.chatty_referal.chatty_referal.TYPE_CHECKING",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع_OTHER_ساورك": "letschatty.models.utils.types.source_types.SourceType.OTHER_SOURCE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع_PURE_AD": "letschatty.models.utils.types.source_types.SourceType.PURE_AD",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع_TOPIC_افتراضي_ساورك": "letschatty.models.utils.types.source_types.SourceType.TOPIC_DEFAULT_SOURCE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع_UTM_ساورك": "letschatty.models.utils.types.source_types.SourceType.UTM_SOURCE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع_افتراضي_ساورك": "letschatty.models.utils.types.source_types.SourceType.DEFAULT_SOURCE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ساورك_أنواع_ساورك_نوع_وهاتساب_افتراضي_ساورك": "letschatty.models.utils.types.source_types.SourceType.WHATSAPP_DEFAULT_SOURCE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_سوبتيب_NONE": "letschatty.models.utils.types.message_types.MessageSubtype.NONE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_سوبتيب_تشاتي_ريسبونس": "letschatty.models.utils.types.message_types.MessageSubtype.CHATTY_RESPONSE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_سوبتيب_تيمبلات": "letschatty.models.utils.types.message_types.MessageSubtype.TEMPLATE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_AUDIO": "letschatty.models.utils.types.message_types.MessageType.AUDIO",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_IMAGE": "letschatty.models.utils.types.message_types.MessageType.IMAGE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_TEXT": "letschatty.models.utils.types.message_types.MessageType.TEXT",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_VIDEO": "letschatty.models.utils.types.message_types.MessageType.VIDEO",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_دوكومينت": "letschatty.models.utils.types.message_types.MessageType.DOCUMENT",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_ريكتيون": "letschatty.models.utils.types.message_types.MessageType.REACTION",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_ستيكير": "letschatty.models.utils.types.message_types.MessageType.STICKER",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_سينترال": "letschatty.models.utils.types.message_types.MessageType.CENTRAL",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_كونتاكت": "letschatty.models.utils.types.message_types.MessageType.CONTACT",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_لوكاتيون": "letschatty.models.utils.types.message_types.MessageType.LOCATION",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_ونسوبورتيد": "letschatty.models.utils.types.message_types.MessageType.UNSUPPORTED",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_أنواع_ميساج_نوع_ينتيراكتيف": "letschatty.models.utils.types.message_types.MessageType.INTERACTIVE",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_ستاتوس_أنواع_ستاتوس_READ": "letschatty.models.utils.types.message_status_types.Status.READ",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_ستاتوس_أنواع_ستاتوس_SENT": "letschatty.models.utils.types.message_status_types.Status.SENT",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_ستاتوس_أنواع_ستاتوس_ديليفيريد": "letschatty.models.utils.types.message_status_types.Status.DELIVERED",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_ستاتوس_أنواع_ستاتوس_فيليد": "letschatty.models.utils.types.message_status_types.Status.FAILED",
    "ليتستشاتي_موديلس_وتيلس_أنواع_ميساج_ستاتوس_أنواع_ستاتوس_ويتينج": "letschatty.models.utils.types.message_status_types.Status.WAITING",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_سوبتيب_READ": "letschatty.models.events.template.TemplateSubtype.READ",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_سوبتيب_SENT": "letschatty.models.events.template.TemplateSubtype.SENT",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_سوبتيب_ديليفيريد": "letschatty.models.events.template.TemplateSubtype.DELIVERED",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_سوبتيب_فيليد": "letschatty.models.events.template.TemplateSubtype.FAILED",
    "ليتستشاتي_موديلس_يفينتس_تيمبلات_تيمبلات_سوبتيب_ويتينج": "letschatty.models.events.template.TemplateSubtype.WAITING",
    "ليتستشاتي_موديلس_يفينتس_سال_سال_سوبتيب_ديليتيد": "letschatty.models.events.sale.SaleSubtype.DELETED",
    "ليتستشاتي_موديلس_يفينتس_سال_سال_سوبتيب_كريتيد": "letschatty.models.events.sale.SaleSubtype.CREATED",
    "ليتستشاتي_موديلس_يفينتس_سال_سال_سوبتيب_وبداتيد": "letschatty.models.events.sale.SaleSubtype.UPDATED",
    "ليتستشاتي_موديلس_يفينتس_كواليتي_سكورينج_كواليتي_سكور_BAD": "letschatty.models.events.quality_scoring.QualityScore.BAD",
    "ليتستشاتي_موديلس_يفينتس_كواليتي_سكورينج_كواليتي_سكور_GOOD": "letschatty.models.events.quality_scoring.QualityScore.GOOD",
    "ليتستشاتي_موديلس_يفينتس_كواليتي_سكورينج_كواليتي_سكور_نيوترال": "letschatty.models.events.quality_scoring.QualityScore.NEUTRAL",
    "ليتستشاتي_موديلس_يفينتس_كونتاكت_بوينت_CP_سوبتيب_ديليتيد": "letschatty.models.events.contact_point.CPSubtype.DELETED",
    "ليتستشاتي_موديلس_يفينتس_كونتاكت_بوينت_CP_سوبتيب_كريتيد": "letschatty.models.events.contact_point.CPSubtype.CREATED",
    "ليتستشاتي_موديلس_يفينتس_كونتاكت_بوينت_CP_سوبتيب_وبداتيد": "letschatty.models.events.contact_point.CPSubtype.UPDATED",
    "ليتستشاتي_موديلس_يفينتس_يفينت_أنواع_يفينت_نوع_NEW_CHAT": "letschatty.models.events.event_types.EventType.NEW_CHAT",
    "ليتستشاتي_موديلس_يفينتس_يفينت_أنواع_يفينت_نوع_SALE": "letschatty.models.events.event_types.EventType.SALE",
    "ليتستشاتي_موديلس_يفينتس_يفينت_أنواع_يفينت_نوع_تيمبلات": "letschatty.models.events.event_types.EventType.TEMPLATE",
    "ليتستشاتي_موديلس_يفينتس_يفينت_أنواع_يفينت_نوع_كواليتي_سكورينج": "letschatty.models.events.event_types.EventType.QUALITY_SCORING",
    "ليتستشاتي_موديلس_يفينتس_يفينت_أنواع_يفينت_نوع_كونتاكت_POINT": "letschatty.models.events.event_types.EventType.CONTACT_POINT",
}

IMPORT_MODULES = ['letschatty', 'letschatty.models.events.base', 'letschatty.models.events.contact_point', 'letschatty.models.events.event_types', 'letschatty.models.events.new_chat', 'letschatty.models.events.quality_scoring', 'letschatty.models.events.sale', 'letschatty.models.events.template', 'letschatty.models.messages.chatty_messages.audio', 'letschatty.models.messages.chatty_messages.base.chatty_message_json', 'letschatty.models.messages.chatty_messages.base.message_base', 'letschatty.models.messages.chatty_messages.button', 'letschatty.models.messages.chatty_messages.central_notification', 'letschatty.models.messages.chatty_messages.contact', 'letschatty.models.messages.chatty_messages.document', 'letschatty.models.messages.chatty_messages.image', 'letschatty.models.messages.chatty_messages.interactive', 'letschatty.models.messages.chatty_messages.location', 'letschatty.models.messages.chatty_messages.reaction', 'letschatty.models.messages.chatty_messages.schema.chatty_context.chatty_context', 'letschatty.models.messages.chatty_messages.schema.chatty_referal.chatty_referal', 'letschatty.models.messages.chatty_messages.sticker', 'letschatty.models.messages.chatty_messages.text', 'letschatty.models.messages.chatty_messages.unknown', 'letschatty.models.messages.chatty_messages.unsupported', 'letschatty.models.messages.chatty_messages.video', 'letschatty.models.messages.messages_request.message_request', 'letschatty.models.utils.types.channel_types', 'letschatty.models.utils.types.country', 'letschatty.models.utils.types.identifier', 'letschatty.models.utils.types.message_status_types', 'letschatty.models.utils.types.message_types', 'letschatty.models.utils.types.phone_number', 'letschatty.models.utils.types.source_types']
IMPORT_CHECK = r"(?<![\w.])(?:letschatty)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LETSCHATTY_HELP = [
    "# letschatty - مكتبة letschatty للغة APL",
]

_LETSCHATTY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _letschatty_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LETSCHATTY_CONSTS:
        return LETSCHATTY_CONSTS[word]
    if word in LETSCHATTY_FUNCS:
        return LETSCHATTY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LETSCHATTY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LETSCHATTY_TOKEN.sub(_letschatty_replace, text)
