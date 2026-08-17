---
style: plain
---

## <module> {doc}

XML serializer.


## Serializer {doc}
Serialize a QuerySet to XML.

## Serializer.start_serialization {doc}

        Start serialization -- open the XML document and the root element.
        

## Serializer.end_serialization {doc}

        End serialization -- end the document.
        

## Serializer.start_object {doc}

        Called as each object is handled.
        

## Serializer.end_object {doc}

        Called after handling all fields for an object.
        

## Serializer.handle_field {doc}

        Handle each field on an object (except for ForeignKeys and
        ManyToManyFields).
        

## Serializer.handle_field#if:getattr(obj, field.name) is not None {lead}
Get a "string version" of the object's data.

## Serializer.handle_field#if:getattr(obj, field.name) is not None/if:field.get_internal_type() == 'JSONField'/assign:value {lead}
Dump value since JSONField.value_to_string() doesn't output
strings.

## Serializer.handle_fk_field {doc}

        Handle a ForeignKey (they need to be treated slightly
        differently from regular fields).
        

## Serializer.handle_fk_field#if:related_att is not None/if:self.use_natural_foreign_keys and hasattr(field.remote_field.model, 'natural_key')/assign:related~2 {lead}
If related object has a natural key, use it

## Serializer.handle_fk_field#if:related_att is not None/if:self.use_natural_foreign_keys and hasattr(field.remote_field.model, 'natural_key')/for:key_value in related {lead}
Iterable natural keys are rolled out as subelements

## Serializer.handle_m2m_field {doc}

        Handle a ManyToManyField. Related objects are only serialized as
        references to the object's PK (i.e. the related *data* is not dumped,
        just the relation).
        

## Serializer.handle_m2m_field.handle_m2m~1 {lead}
If the objects in the m2m have a natural key, use it

## Serializer.handle_m2m_field.handle_m2m~1#call:self.xml.startElement {lead}
Iterable natural keys are rolled out as subelements

## Serializer._start_relational_field {doc}
Output the <field> element for relational fields.

## Deserializer {doc}
Deserialize XML.

## Deserializer._make_parser {doc}
Create a hardened XML parser (no custom/external entities).

## Deserializer._handle_object {doc}
Convert an <object> node to a DeserializedObject.

## Deserializer._handle_object#assign:Model {lead}
Look up the model using the model loading mechanism. If this fails,
bail.

## Deserializer._handle_object#assign:data {lead}
Start building a data dictionary from the object.

## Deserializer._handle_object#assign:m2m_data {lead}
Also start building a dict of m2m data (this is saved as
{m2m_accessor_attribute : [list_of_related_objects]})

## Deserializer._handle_object#for:field_node in node.getElementsByTagName("field") {lead}
Deserialize each field.

## Deserializer._handle_object#for:field_node in node.getElementsByTagName("field")/assign:field_name {lead}
If the field is missing the name attribute, bail (are you
sensing a pattern here?)

## Deserializer._handle_object#for:field_node in node.getElementsByTagName("field")/if:self.ignore and field_name not in field_names {lead}
Get the field from the Model. This will raise a
FieldDoesNotExist if, well, the field doesn't exist, which will
be propagated correctly unless ignorenonexistent=True is used.

## Deserializer._handle_object#for:field_node in node.getElementsByTagName("field")/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel) {lead}
As is usually the case, relation fields get the special treatment.

## Deserializer._handle_object#for:field_node in node.getElementsByTagName("field")/if:field.remote_field and isinstance(field.remote_field, models.ManyToManyRel)/else/if:field_node.getElementsByTagName('None')/else/if:field.get_internal_type() == 'JSONField' {lead}
Load value since JSONField.to_python() outputs strings.

## Deserializer._handle_object#return {lead}
Return a DeserializedObject so that the m2m data has a place to live.

## Deserializer._handle_fk_field_node {doc}

        Handle a <field> node for a ForeignKey
        

## Deserializer._handle_fk_field_node#if:node.getElementsByTagName('None') {lead}
Check if there is a child node named 'None', returning None if so.

## Deserializer._handle_fk_field_node#if:node.getElementsByTagName('None')/else/if:hasattr(model._default_manager, 'get_by_natural_key')/if:keys/assign:field_value {lead}
If there are 'natural' subelements, it must be a natural key

## Deserializer._handle_fk_field_node#if:node.getElementsByTagName('None')/else/if:hasattr(model._default_manager, 'get_by_natural_key')/if:keys/if:field.remote_field.model._meta.pk.remote_field {lead}
If this is a natural foreign key to an object that
has a FK/O2O as the foreign key, use the FK value

## Deserializer._handle_fk_field_node#if:node.getElementsByTagName('None')/else/if:hasattr(model._default_manager, 'get_by_natural_key')/if:keys/else/assign:field_value {lead}
Otherwise, treat like a normal PK

## Deserializer._handle_m2m_field_node {doc}

        Handle a <field> node for a ManyToManyField.
        

## Deserializer._handle_m2m_field_node.m2m_convert~1#if:keys/assign:field_value {lead}
If there are 'natural' subelements, it must be a natural key

## Deserializer._handle_m2m_field_node.m2m_convert~1#if:keys/else/assign:obj_pk {lead}
Otherwise, treat like a normal PK value.

## Deserializer._get_model_from_node {doc}

        Look up a model from a <object model=...> or a <field rel=... to=...>
        node.
        

## getInnerText {doc}
Get all the inner text of a DOM node (recursively).

## getInnerText#assign:inner_text {lead}
inspired by https://mail.python.org/pipermail/xml-sig/2005-March/011022.html

## DefusedExpatParser {lead}
Below code based on Christian Heimes' defusedxml

## DefusedExpatParser {doc}

    An expat parser hardened against XML bomb attacks.

    Forbid DTDs, external entity references
    

## DefusedExpatParser.unparsed_entity_decl#raise:EntitiesForbidden {lead}
expat 1.2

## DefusedXmlException {doc}
Base exception.

## DTDForbidden {doc}
Document type definition is forbidden.

## EntitiesForbidden {doc}
Entity definition is forbidden.

## ExternalReferenceForbidden {doc}
Resolving an external reference is forbidden.
