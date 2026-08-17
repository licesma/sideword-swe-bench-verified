---
style: plain
---

## get_normalized_value#if:isinstance(value, Model)/for:source in sources/try/except:AttributeError/return {lead}
A case like Restaurant.objects.filter(place=restaurant_instance),
where place is a OneToOneField and the primary key of Restaurant.

## RelatedIn.rhs {lead}
If we get here, we are dealing with single-column relations.

## RelatedIn.get_prep_lookup#if:not isinstance(self.lhs, MultiColSource) and self.rhs_is_direct_value()/if:hasattr(self.lhs.output_field, 'get_path_info') {lead}
We need to run the related field's get_prep_value(). Consider case
ForeignKey to IntegerField given value 'abc'. The ForeignKey itself
doesn't have validation for non-integers, so we must run validation
using the target field.

## RelatedIn.get_prep_lookup#if:not isinstance(self.lhs, MultiColSource) and self.rhs_is_direct_value()/if:hasattr(self.lhs.output_field, 'get_path_info')/assign:target_field {lead}
Run the target field's get_prep_value. We can safely assume there is
only one as we don't get to the direct value branch otherwise.

## RelatedIn.as_sql#if:isinstance(self.lhs, MultiColSource)/import:django.db.models.sql.where {lead}
For multicolumn lookups we need to build a multicolumn where clause.
This clause is either a SubqueryConstraint (for values that need to be compiled to
SQL) or an OR-combined list of (col1 = val1 AND col2 = val2 AND ...) clauses.

## RelatedIn.as_sql#if:isinstance(self.lhs, MultiColSource)/else/if:not getattr(self.rhs, 'has_select_fields', True) and not getattr(self.lhs.field.target_field, 'primary_key', False)/if:getattr(self.lhs.output_field, 'primary_key', False) and self.lhs.output_field.model == self.rhs.model/assign:target_field {lead}
A case like Restaurant.objects.filter(place__in=restaurant_qs),
where place is a OneToOneField and the primary key of
Restaurant.

## RelatedLookupMixin.rhs {lead}
If we get here, we are dealing with single-column relations.

## RelatedLookupMixin.get_prep_lookup#if:not isinstance(self.lhs, MultiColSource) and not hasattr(self.rhs, 'resolve_expression')/if:self.prepare_rhs and hasattr(self.lhs.output_field, 'get_path_info') {lead}
We need to run the related field's get_prep_value(). Consider case
ForeignKey to IntegerField given value 'abc'. The ForeignKey itself
doesn't have validation for non-integers, so we must run validation
using the target field.

## RelatedLookupMixin.get_prep_lookup#if:not isinstance(self.lhs, MultiColSource) and not hasattr(self.rhs, 'resolve_expression')/if:self.prepare_rhs and hasattr(self.lhs.output_field, 'get_path_info')/assign:target_field {lead}
Get the target field. We can safely assume there is only one
as we don't get to the direct value branch otherwise.
