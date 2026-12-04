# Protocol Documentation
<a name="top"></a>

## Table of Contents

- [validation/v1/predefined_string_rules.proto](#validation_v1_predefined_string_rules-proto)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)
    - [File-level Extensions](#validation_v1_predefined_string_rules-proto-extensions)

- [ar/v1/provenance.proto](#ar_v1_provenance-proto)
    - [ARContentProvenance](#ar-v1-ARContentProvenance)

    - [ARContentOrigin](#ar-v1-ARContentOrigin)
    - [AdaptiveParticipation](#ar-v1-AdaptiveParticipation)

- [common/v1/actor.proto](#common_v1_actor-proto)
    - [ActorRef](#common-v1-ActorRef)

    - [ActorKind](#common-v1-ActorKind)

- [capability/v1/actor_skill.proto](#capability_v1_actor_skill-proto)
    - [ActorSkill](#capability-v1-ActorSkill)
    - [ActorSkills](#capability-v1-ActorSkills)
    - [SkillEvidenceStats](#capability-v1-SkillEvidenceStats)
    - [ValidityPolicyRef](#capability-v1-ValidityPolicyRef)

    - [SkillInvalidityReason](#capability-v1-SkillInvalidityReason)
    - [SkillLevel](#capability-v1-SkillLevel)
    - [SkillNextAction](#capability-v1-SkillNextAction)
    - [SkillStatus](#capability-v1-SkillStatus)

- [common/v1/key_value_constraint.proto](#common_v1_key_value_constraint-proto)
    - [KeyValueConstraint](#common-v1-KeyValueConstraint)

    - [ConstraintOperator](#common-v1-ConstraintOperator)

- [capability/v1/skill_requirement.proto](#capability_v1_skill_requirement-proto)
    - [SkillRequirement](#capability-v1-SkillRequirement)

- [ar/v1/action.proto](#ar_v1_action-proto)
    - [ActionAddMessage](#ar-v1-ActionAddMessage)
    - [ActionMessage](#ar-v1-ActionMessage)
    - [ActionMessages](#ar-v1-ActionMessages)
    - [ActionUpdateMessage](#ar-v1-ActionUpdateMessage)
    - [RequestActionOwnership](#ar-v1-RequestActionOwnership)

    - [ActionType](#ar-v1-ActionType)

- [ar/v1/events.proto](#ar_v1_events-proto)
    - [ExchangeSupport](#ar-v1-ExchangeSupport)
    - [ExchangeType](#ar-v1-ExchangeType)
    - [HandlerRequirement](#ar-v1-HandlerRequirement)
    - [SupportedExchangesMessage](#ar-v1-SupportedExchangesMessage)

    - [CommandType](#ar-v1-CommandType)
    - [EventType](#ar-v1-EventType)
    - [HandlerCardinality](#ar-v1-HandlerCardinality)
    - [PlanType](#ar-v1-PlanType)
    - [TelemetryType](#ar-v1-TelemetryType)

- [ar/v1/execution_contract.proto](#ar_v1_execution_contract-proto)
    - [ExecutionContract](#ar-v1-ExecutionContract)

- [common/v1/signal.proto](#common_v1_signal-proto)
    - [SignalCatalog](#common-v1-SignalCatalog)
    - [SignalDefinition](#common-v1-SignalDefinition)

    - [SignalDataType](#common-v1-SignalDataType)
    - [SignalSemantic](#common-v1-SignalSemantic)

- [resources/v1/asset_adapter.proto](#resources_v1_asset_adapter-proto)
    - [AssetAdapterCommandCapability](#resources-v1-AssetAdapterCommandCapability)
    - [AssetAdapterInfoMessage](#resources-v1-AssetAdapterInfoMessage)
    - [AssetAdapterTelemetryCapability](#resources-v1-AssetAdapterTelemetryCapability)
    - [AssetControllerIdentity](#resources-v1-AssetControllerIdentity)

    - [AssetAdapterCommandType](#resources-v1-AssetAdapterCommandType)
    - [AssetAdapterTelemetryType](#resources-v1-AssetAdapterTelemetryType)

- [resources/v1/asset_definition.proto](#resources_v1_asset_definition-proto)
    - [AssetDefinition](#resources-v1-AssetDefinition)
    - [AssetDefinitions](#resources-v1-AssetDefinitions)
    - [VisionCapability](#resources-v1-VisionCapability)

    - [AssetType](#resources-v1-AssetType)
    - [ValidationMode](#resources-v1-ValidationMode)

- [robot/v1/robot_adapter.proto](#robot_v1_robot_adapter-proto)
    - [RobotAdapterCommandCapability](#robot-v1-RobotAdapterCommandCapability)
    - [RobotAdapterInfoMessage](#robot-v1-RobotAdapterInfoMessage)
    - [RobotAdapterPlanCapability](#robot-v1-RobotAdapterPlanCapability)
    - [RobotAdapterTelemetryCapability](#robot-v1-RobotAdapterTelemetryCapability)
    - [RobotControllerIdentity](#robot-v1-RobotControllerIdentity)

    - [RobotAdapterCommandType](#robot-v1-RobotAdapterCommandType)
    - [RobotAdapterPlanType](#robot-v1-RobotAdapterPlanType)
    - [RobotAdapterTelemetryType](#robot-v1-RobotAdapterTelemetryType)

- [resources/v1/resource_requirement.proto](#resources_v1_resource_requirement-proto)
    - [ConsumerResourceRequirement](#resources-v1-ConsumerResourceRequirement)
    - [ResourceAssetTypeRequirement](#resources-v1-ResourceAssetTypeRequirement)
    - [ResourceCommandRequirement](#resources-v1-ResourceCommandRequirement)
    - [ResourcePlanRequirement](#resources-v1-ResourcePlanRequirement)
    - [ResourceRequirement](#resources-v1-ResourceRequirement)
    - [ResourceRequirements](#resources-v1-ResourceRequirements)
    - [ResourceSignalRequirement](#resources-v1-ResourceSignalRequirement)
    - [ResourceTelemetryRequirement](#resources-v1-ResourceTelemetryRequirement)

    - [ResourceRequirementLevel](#resources-v1-ResourceRequirementLevel)

- [ar/v1/input_slot.proto](#ar_v1_input_slot-proto)
    - [ARActorSelector](#ar-v1-ARActorSelector)
    - [ARInputSlotAddMessage](#ar-v1-ARInputSlotAddMessage)
    - [ARInputSlotDeleteMessage](#ar-v1-ARInputSlotDeleteMessage)
    - [ARInputSlotMessage](#ar-v1-ARInputSlotMessage)
    - [ARInputSlotMessages](#ar-v1-ARInputSlotMessages)
    - [ARInputSlotUpdateMessage](#ar-v1-ARInputSlotUpdateMessage)
    - [ARRunContextSelector](#ar-v1-ARRunContextSelector)

    - [ARContextSlotType](#ar-v1-ARContextSlotType)
    - [ARResourceSlotType](#ar-v1-ARResourceSlotType)
    - [ARRunSelection](#ar-v1-ARRunSelection)

- [ar/v1/generation.proto](#ar_v1_generation-proto)
    - [ContextInput](#ar-v1-ContextInput)

    - [DefinitionGeneration](#ar-v1-DefinitionGeneration)

- [common/v1/catalog_status.proto](#common_v1_catalog_status-proto)
    - [CatalogStatus](#common-v1-CatalogStatus)

- [common/v1/color.proto](#common_v1_color-proto)
    - [Color](#common-v1-Color)

- [geometry/v1/anchor.proto](#geometry_v1_anchor-proto)
    - [Anchor](#geometry-v1-Anchor)

- [geometry/v1/point.proto](#geometry_v1_point-proto)
    - [Point](#geometry-v1-Point)

- [geometry/v1/quad.proto](#geometry_v1_quad-proto)
    - [Quad](#geometry-v1-Quad)

- [geometry/v1/pose.proto](#geometry_v1_pose-proto)
    - [LocalizedPose](#geometry-v1-LocalizedPose)
    - [Pose](#geometry-v1-Pose)

    - [LocalizedState](#geometry-v1-LocalizedState)

- [geometry/v1/vector3.proto](#geometry_v1_vector3-proto)
    - [Vector3](#geometry-v1-Vector3)

- [common/v1/property.proto](#common_v1_property-proto)
    - [AnchorExtras](#common-v1-AnchorExtras)
    - [ColorExtras](#common-v1-ColorExtras)
    - [CreatePropertyMessage](#common-v1-CreatePropertyMessage)
    - [EnumExtras](#common-v1-EnumExtras)
    - [EnumOption](#common-v1-EnumOption)
    - [NumberExtras](#common-v1-NumberExtras)
    - [PoseExtras](#common-v1-PoseExtras)
    - [PropertyDefinition](#common-v1-PropertyDefinition)
    - [PropertyDefinitions](#common-v1-PropertyDefinitions)
    - [PropertyInstance](#common-v1-PropertyInstance)
    - [PropertyInstanceUpdate](#common-v1-PropertyInstanceUpdate)
    - [PropertyInstances](#common-v1-PropertyInstances)
    - [PropertyTemplate](#common-v1-PropertyTemplate)
    - [PropertyValue](#common-v1-PropertyValue)
    - [Vector3Extras](#common-v1-Vector3Extras)

    - [PropertyGroup](#common-v1-PropertyGroup)
    - [PropertyOrigin](#common-v1-PropertyOrigin)
    - [PropertyPermission](#common-v1-PropertyPermission)
    - [PropertyScope](#common-v1-PropertyScope)
    - [PropertySemanticRole](#common-v1-PropertySemanticRole)
    - [PropertyType](#common-v1-PropertyType)

- [ar/v1/action_definition.proto](#ar_v1_action_definition-proto)
    - [ActionDefinition](#ar-v1-ActionDefinition)
    - [ActionDefinitions](#ar-v1-ActionDefinitions)

    - [ActionGroup](#ar-v1-ActionGroup)

- [ar/v1/ar_config_binding.proto](#ar_v1_ar_config_binding-proto)
    - [ARConfigBindingMessage](#ar-v1-ARConfigBindingMessage)
    - [ARConfigBindingMessages](#ar-v1-ARConfigBindingMessages)
    - [ARResourceBinding](#ar-v1-ARResourceBinding)
    - [ARResourceRequirementConsumer](#ar-v1-ARResourceRequirementConsumer)
    - [ARUnmetResourceRequirement](#ar-v1-ARUnmetResourceRequirement)

    - [ARResourceBindingStatus](#ar-v1-ARResourceBindingStatus)

- [ar/v1/ar_binding_candidates.proto](#ar_v1_ar_binding_candidates-proto)
    - [ARBindingCandidate](#ar-v1-ARBindingCandidate)
    - [ARBindingCandidatesRequest](#ar-v1-ARBindingCandidatesRequest)
    - [ARBindingCandidatesResponse](#ar-v1-ARBindingCandidatesResponse)
    - [ARResourceRequirementUsage](#ar-v1-ARResourceRequirementUsage)

- [ar/v1/presentation_binding.proto](#ar_v1_presentation_binding-proto)
    - [PresentationBinding](#ar-v1-PresentationBinding)
    - [PresentationBindingReset](#ar-v1-PresentationBindingReset)
    - [PresentationBindingUpdate](#ar-v1-PresentationBindingUpdate)

- [ar/v1/ar_config.proto](#ar_v1_ar_config-proto)
    - [ARConfigAddMessage](#ar-v1-ARConfigAddMessage)
    - [ARConfigInfoMessage](#ar-v1-ARConfigInfoMessage)
    - [ARConfigInfoMessages](#ar-v1-ARConfigInfoMessages)
    - [ARConfigMessage](#ar-v1-ARConfigMessage)
    - [ARConfigMessages](#ar-v1-ARConfigMessages)
    - [ARConfigUpdateMessage](#ar-v1-ARConfigUpdateMessage)

    - [ARConfigPrimaryType](#ar-v1-ARConfigPrimaryType)

- [ar/v1/feedback.proto](#ar_v1_feedback-proto)
    - [FeedbackAddMessage](#ar-v1-FeedbackAddMessage)
    - [FeedbackMessage](#ar-v1-FeedbackMessage)
    - [FeedbackMessages](#ar-v1-FeedbackMessages)
    - [FeedbackUpdateMessage](#ar-v1-FeedbackUpdateMessage)
    - [RequestFeedbackOwnership](#ar-v1-RequestFeedbackOwnership)

    - [FeedbackType](#ar-v1-FeedbackType)

- [ar/v1/property_influence.proto](#ar_v1_property_influence-proto)
    - [PropertyInfluence](#ar-v1-PropertyInfluence)

    - [AssistanceScalingAxis](#ar-v1-AssistanceScalingAxis)
    - [PropertyInfluenceType](#ar-v1-PropertyInfluenceType)

- [ar/v1/semantic_source.proto](#ar_v1_semantic_source-proto)
    - [SemanticSourceRequirement](#ar-v1-SemanticSourceRequirement)

    - [AssistanceSemantic](#ar-v1-AssistanceSemantic)
    - [SemanticSourceType](#ar-v1-SemanticSourceType)
    - [SemanticValueType](#ar-v1-SemanticValueType)

- [ar/v1/feedback_capability.proto](#ar_v1_feedback_capability-proto)
    - [FeedbackCapability](#ar-v1-FeedbackCapability)

- [ar/v1/feedback_features.proto](#ar_v1_feedback_features-proto)
    - [FeedbackFeature](#ar-v1-FeedbackFeature)

- [ar/v1/feedback_definition.proto](#ar_v1_feedback_definition-proto)
    - [FeedbackDefinition](#ar-v1-FeedbackDefinition)
    - [FeedbackDefinitions](#ar-v1-FeedbackDefinitions)

    - [FeedbackGroup](#ar-v1-FeedbackGroup)

- [ar/v1/function.proto](#ar_v1_function-proto)
    - [FunctionAddMessage](#ar-v1-FunctionAddMessage)
    - [FunctionMessage](#ar-v1-FunctionMessage)
    - [FunctionMessages](#ar-v1-FunctionMessages)
    - [FunctionUpdateMessage](#ar-v1-FunctionUpdateMessage)

    - [FunctionType](#ar-v1-FunctionType)

- [ar/v1/function_definition.proto](#ar_v1_function_definition-proto)
    - [FunctionDefinition](#ar-v1-FunctionDefinition)
    - [FunctionDefinitions](#ar-v1-FunctionDefinitions)

    - [FunctionGroup](#ar-v1-FunctionGroup)

- [ar/v1/presentation_strategy.proto](#ar_v1_presentation_strategy-proto)
    - [AssistancePresentationRule](#ar-v1-AssistancePresentationRule)
    - [PresentationFidelityAnchor](#ar-v1-PresentationFidelityAnchor)
    - [PresentationRole](#ar-v1-PresentationRole)
    - [PresentationRolePreset](#ar-v1-PresentationRolePreset)
    - [PresentationStrategies](#ar-v1-PresentationStrategies)
    - [PresentationStrategy](#ar-v1-PresentationStrategy)
    - [PresentationStrategyAdd](#ar-v1-PresentationStrategyAdd)
    - [PropertyValueAssignment](#ar-v1-PropertyValueAssignment)

    - [PresentationFidelity](#ar-v1-PresentationFidelity)

- [common/v1/enums.proto](#common_v1_enums-proto)
    - [CollaborationMode](#common-v1-CollaborationMode)
    - [ResourceStatus](#common-v1-ResourceStatus)
    - [SafetyRelevance](#common-v1-SafetyRelevance)

- [capability/v1/actor_constraint.proto](#capability_v1_actor_constraint-proto)
    - [ActorConstraint](#capability-v1-ActorConstraint)

- [capability/v1/capability_profile.proto](#capability_v1_capability_profile-proto)
    - [CapabilityProfile](#capability-v1-CapabilityProfile)

- [capability/v1/skill_definition.proto](#capability_v1_skill_definition-proto)
    - [SkillDefinition](#capability-v1-SkillDefinition)
    - [SkillDefinitions](#capability-v1-SkillDefinitions)

    - [SkillDomain](#capability-v1-SkillDomain)
    - [ToolRole](#capability-v1-ToolRole)

- [capability/v1/tool_requirement.proto](#capability_v1_tool_requirement-proto)
    - [ToolRequirement](#capability-v1-ToolRequirement)

    - [ToolProperty](#capability-v1-ToolProperty)

- [capability/v1/validity_policy.proto](#capability_v1_validity_policy-proto)
    - [ValidityPolicies](#capability-v1-ValidityPolicies)
    - [ValidityPolicy](#capability-v1-ValidityPolicy)

- [common/v1/clone.proto](#common_v1_clone-proto)
    - [CloneMessage](#common-v1-CloneMessage)

- [common/v1/delete.proto](#common_v1_delete-proto)
    - [DeleteMessage](#common-v1-DeleteMessage)

- [common/v1/display_text.proto](#common_v1_display_text-proto)
    - [DisplayText](#common-v1-DisplayText)

- [common/v1/empty.proto](#common_v1_empty-proto)
    - [EmptyMessage](#common-v1-EmptyMessage)

- [common/v1/external_references.proto](#common_v1_external_references-proto)
    - [ExternalReference](#common-v1-ExternalReference)

- [common/v1/get.proto](#common_v1_get-proto)
    - [GetByFieldMessage](#common-v1-GetByFieldMessage)
    - [GetByIdMessage](#common-v1-GetByIdMessage)
    - [GetMessage](#common-v1-GetMessage)

- [common/v1/log.proto](#common_v1_log-proto)
    - [LogAttribute](#common-v1-LogAttribute)
    - [LogAttributeValue](#common-v1-LogAttributeValue)
    - [LogException](#common-v1-LogException)
    - [LogRecord](#common-v1-LogRecord)
    - [LogRecords](#common-v1-LogRecords)
    - [LogResource](#common-v1-LogResource)
    - [LogSource](#common-v1-LogSource)

    - [LogSeverity](#common-v1-LogSeverity)

- [common/v1/ref.proto](#common_v1_ref-proto)
    - [NamedRef](#common-v1-NamedRef)
    - [Ref](#common-v1-Ref)

- [common/v1/time.proto](#common_v1_time-proto)
    - [EstimatedDuration](#common-v1-EstimatedDuration)
    - [TimeWindow](#common-v1-TimeWindow)

- [geometry/v1/local_target.proto](#geometry_v1_local_target-proto)
    - [LocalTarget](#geometry-v1-LocalTarget)

- [geometry/v1/wrench.proto](#geometry_v1_wrench-proto)
    - [Wrench](#geometry-v1-Wrench)

- [geometry/v1/zone.proto](#geometry_v1_zone-proto)
    - [ZoneDefinition](#geometry-v1-ZoneDefinition)
    - [ZoneDefinitions](#geometry-v1-ZoneDefinitions)

- [variance/v1/variant_condition.proto](#variance_v1_variant_condition-proto)
    - [AxisCondition](#variance-v1-AxisCondition)
    - [VariantCondition](#variance-v1-VariantCondition)

- [process/v1/sequence_definition.proto](#process_v1_sequence_definition-proto)
    - [SequenceDefinition](#process-v1-SequenceDefinition)
    - [SequenceDefinitions](#process-v1-SequenceDefinitions)

    - [SequenceOperator](#process-v1-SequenceOperator)

- [resources/v1/container_definition.proto](#resources_v1_container_definition-proto)
    - [ContainerDefinition](#resources-v1-ContainerDefinition)
    - [ContainerDefinitions](#resources-v1-ContainerDefinitions)
    - [ContainerSlotDefinition](#resources-v1-ContainerSlotDefinition)
    - [ContainerSlotRef](#resources-v1-ContainerSlotRef)

    - [ContainerSlotType](#resources-v1-ContainerSlotType)
    - [ContainerType](#resources-v1-ContainerType)

- [process/v1/task_definition.proto](#process_v1_task_definition-proto)
    - [ContainerTarget](#process-v1-ContainerTarget)
    - [OrientationConstraint](#process-v1-OrientationConstraint)
    - [ProductTarget](#process-v1-ProductTarget)
    - [QuantityRequirement](#process-v1-QuantityRequirement)
    - [ResourceTarget](#process-v1-ResourceTarget)
    - [TaskConstraint](#process-v1-TaskConstraint)
    - [TaskDefinition](#process-v1-TaskDefinition)
    - [TaskDefinitions](#process-v1-TaskDefinitions)
    - [TaskEndpoint](#process-v1-TaskEndpoint)
    - [TaskExecutionPolicy](#process-v1-TaskExecutionPolicy)
    - [TaskOverride](#process-v1-TaskOverride)
    - [TaskTarget](#process-v1-TaskTarget)
    - [ValidationRequirement](#process-v1-ValidationRequirement)

    - [ActorUnavailabilityPolicy](#process-v1-ActorUnavailabilityPolicy)
    - [TaskAssignmentPreference](#process-v1-TaskAssignmentPreference)
    - [TaskType](#process-v1-TaskType)

- [process/v1/process_recipe.proto](#process_v1_process_recipe-proto)
    - [AddChildSequenceRequest](#process-v1-AddChildSequenceRequest)
    - [AddChildTaskRequest](#process-v1-AddChildTaskRequest)
    - [AddRootSequenceRequest](#process-v1-AddRootSequenceRequest)
    - [CreateProcessRecipe](#process-v1-CreateProcessRecipe)
    - [MoveTaskRequest](#process-v1-MoveTaskRequest)
    - [ProcessRecipe](#process-v1-ProcessRecipe)
    - [ProcessRecipes](#process-v1-ProcessRecipes)
    - [RecipeApplicability](#process-v1-RecipeApplicability)
    - [RemoveSequenceRequest](#process-v1-RemoveSequenceRequest)
    - [RemoveTaskRequest](#process-v1-RemoveTaskRequest)
    - [UpdateSequenceDefinition](#process-v1-UpdateSequenceDefinition)
    - [UpdateTaskDefinition](#process-v1-UpdateTaskDefinition)

    - [ProcessType](#process-v1-ProcessType)

- [variance/v1/variant_configuration.proto](#variance_v1_variant_configuration-proto)
    - [NamedVariantChoice](#variance-v1-NamedVariantChoice)
    - [NamedVariantConfiguration](#variance-v1-NamedVariantConfiguration)
    - [VariantConfiguration](#variance-v1-VariantConfiguration)
    - [VariantSelection](#variance-v1-VariantSelection)

- [process/v1/generation_requests.proto](#process_v1_generation_requests-proto)
    - [DraftDisassemblyProcessRecipeGenerateRequest](#process-v1-DraftDisassemblyProcessRecipeGenerateRequest)
    - [DraftProcessRecipeGenerateIssue](#process-v1-DraftProcessRecipeGenerateIssue)
    - [DraftProcessRecipeGenerateRequest](#process-v1-DraftProcessRecipeGenerateRequest)
    - [DraftProcessRecipeGenerateResult](#process-v1-DraftProcessRecipeGenerateResult)

    - [VariantGenerationMode](#process-v1-VariantGenerationMode)

- [product/v1/part_family.proto](#product_v1_part_family-proto)
    - [PartFamilies](#product-v1-PartFamilies)
    - [PartFamily](#product-v1-PartFamily)
    - [PartFamilyDimension](#product-v1-PartFamilyDimension)
    - [PartFamilyMembership](#product-v1-PartFamilyMembership)
    - [PartFamilyMembership.ValuesEntry](#product-v1-PartFamilyMembership-ValuesEntry)

    - [PartFamilyKind](#product-v1-PartFamilyKind)

- [product/v1/part_definition.proto](#product_v1_part_definition-proto)
    - [Dimensions](#product-v1-Dimensions)
    - [MaterialSpec](#product-v1-MaterialSpec)
    - [PartDefinition](#product-v1-PartDefinition)
    - [PartDefinitions](#product-v1-PartDefinitions)
    - [PartHandlingProfile](#product-v1-PartHandlingProfile)
    - [PartProcessProfile](#product-v1-PartProcessProfile)

    - [MaterialCategory](#product-v1-MaterialCategory)
    - [PartType](#product-v1-PartType)

- [process/v1/kitting_generation.proto](#process_v1_kitting_generation-proto)
    - [DraftKittingProcessRecipeGenerateRequest](#process-v1-DraftKittingProcessRecipeGenerateRequest)
    - [KittingItemRoutingOverride](#process-v1-KittingItemRoutingOverride)

    - [KittingAggregationMode](#process-v1-KittingAggregationMode)
    - [KittingBomMode](#process-v1-KittingBomMode)
    - [KittingItemAction](#process-v1-KittingItemAction)
    - [KittingItemOrder](#process-v1-KittingItemOrder)
    - [KittingItemValidationMode](#process-v1-KittingItemValidationMode)
    - [KittingTaskGranularity](#process-v1-KittingTaskGranularity)
    - [UnresolvedKittingItemPolicy](#process-v1-UnresolvedKittingItemPolicy)

- [product/v1/assembly_node.proto](#product_v1_assembly_node-proto)
    - [AssemblyNode](#product-v1-AssemblyNode)

    - [JoinMethod](#product-v1-JoinMethod)
    - [NodeKind](#product-v1-NodeKind)

- [product/v1/part_instance.proto](#product_v1_part_instance-proto)
    - [PartInstance](#product-v1-PartInstance)
    - [PartInstanceLocation](#product-v1-PartInstanceLocation)
    - [PartInstances](#product-v1-PartInstances)
    - [QuantityStatus](#product-v1-QuantityStatus)

- [product/v1/part_instance_requests.proto](#product_v1_part_instance_requests-proto)
    - [BulkCreatePartInstancesRequest](#product-v1-BulkCreatePartInstancesRequest)
    - [PartInstanceBulkCreateSpec](#product-v1-PartInstanceBulkCreateSpec)

- [variance/v1/variant_axis.proto](#variance_v1_variant_axis-proto)
    - [DerivedVariantOption](#variance-v1-DerivedVariantOption)
    - [VariantAxis](#variance-v1-VariantAxis)
    - [VariantDerivation](#variance-v1-VariantDerivation)
    - [VariantOption](#variance-v1-VariantOption)

- [variance/v1/variant_group.proto](#variance_v1_variant_group-proto)
    - [VariantGroup](#variance-v1-VariantGroup)

- [product/v1/product_definition.proto](#product_v1_product_definition-proto)
    - [ProductDefinition](#product-v1-ProductDefinition)
    - [ProductDefinitions](#product-v1-ProductDefinitions)

- [resources/v1/model.proto](#resources_v1_model-proto)
    - [FileLocation](#resources-v1-FileLocation)
    - [ImageAssetRef](#resources-v1-ImageAssetRef)
    - [ModelArtifact](#resources-v1-ModelArtifact)
    - [ModelArtifacts](#resources-v1-ModelArtifacts)
    - [ModelAssetRef](#resources-v1-ModelAssetRef)
    - [SidecarAssetRef](#resources-v1-SidecarAssetRef)

    - [ImageAssetFormat](#resources-v1-ImageAssetFormat)
    - [ModelAssetFormat](#resources-v1-ModelAssetFormat)
    - [ModelAssetRole](#resources-v1-ModelAssetRole)
    - [ModelAxis](#resources-v1-ModelAxis)
    - [ModelGroup](#resources-v1-ModelGroup)
    - [ModelStorageBackend](#resources-v1-ModelStorageBackend)
    - [ModelUnit](#resources-v1-ModelUnit)
    - [SidecarAssetFormat](#resources-v1-SidecarAssetFormat)

- [resources/v1/model_requests.proto](#resources_v1_model_requests-proto)
    - [CreateModelArtifact](#resources-v1-CreateModelArtifact)
    - [UploadedObject](#resources-v1-UploadedObject)

- [service/v1/response.proto](#service_v1_response-proto)
    - [Response](#service-v1-Response)
    - [ValidationViolation](#service-v1-ValidationViolation)

    - [MutationStatus](#service-v1-MutationStatus)

- [product/v1/product_import.proto](#product_v1_product_import-proto)
    - [ImportProduct](#product-v1-ImportProduct)
    - [ImportProductResult](#product-v1-ImportProductResult)
    - [ImportedEntity](#product-v1-ImportedEntity)
    - [ImportedModel](#product-v1-ImportedModel)
    - [ImportedPart](#product-v1-ImportedPart)
    - [ImportedPartFamily](#product-v1-ImportedPartFamily)
    - [ImportedPartFamilyMembership](#product-v1-ImportedPartFamilyMembership)
    - [ImportedPartFamilyMembership.ValuesEntry](#product-v1-ImportedPartFamilyMembership-ValuesEntry)
    - [ImportedPartFamilyMemberships](#product-v1-ImportedPartFamilyMemberships)

    - [ProductImportMode](#product-v1-ProductImportMode)

- [resources/v1/asset_adapter_definition.proto](#resources_v1_asset_adapter_definition-proto)
    - [AssetAdapterDefinition](#resources-v1-AssetAdapterDefinition)
    - [AssetAdapterDefinitions](#resources-v1-AssetAdapterDefinitions)

- [resources/v1/asset_instance.proto](#resources_v1_asset_instance-proto)
    - [AssetInstance](#resources-v1-AssetInstance)
    - [AssetInstances](#resources-v1-AssetInstances)

- [resources/v1/placement.proto](#resources_v1_placement-proto)
    - [AssetPlacement](#resources-v1-AssetPlacement)
    - [MarkerPlacement](#resources-v1-MarkerPlacement)
    - [RobotPlacement](#resources-v1-RobotPlacement)
    - [ToolPlacement](#resources-v1-ToolPlacement)

- [resources/v1/cell_definition.proto](#resources_v1_cell_definition-proto)
    - [CellDefinition](#resources-v1-CellDefinition)
    - [CellDefinitions](#resources-v1-CellDefinitions)

    - [CellStatus](#resources-v1-CellStatus)

- [resources/v1/container_import.proto](#resources_v1_container_import-proto)
    - [ImportContainer](#resources-v1-ImportContainer)
    - [ImportContainerResult](#resources-v1-ImportContainerResult)
    - [ImportedSlotReferences](#resources-v1-ImportedSlotReferences)

- [resources/v1/container_instance.proto](#resources_v1_container_instance-proto)
    - [ContainerInstance](#resources-v1-ContainerInstance)
    - [ContainerInstances](#resources-v1-ContainerInstances)
    - [ContainerLocation](#resources-v1-ContainerLocation)

- [resources/v1/device.proto](#resources_v1_device-proto)
    - [DeviceHeartbeat](#resources-v1-DeviceHeartbeat)
    - [DeviceMessage](#resources-v1-DeviceMessage)
    - [DeviceMessages](#resources-v1-DeviceMessages)

    - [DeviceBatteryStatus](#resources-v1-DeviceBatteryStatus)
    - [DeviceStatus](#resources-v1-DeviceStatus)
    - [DeviceType](#resources-v1-DeviceType)

- [resources/v1/line_definition.proto](#resources_v1_line_definition-proto)
    - [LineDefinition](#resources-v1-LineDefinition)
    - [LineDefinitions](#resources-v1-LineDefinitions)

    - [LineStatus](#resources-v1-LineStatus)
    - [LineType](#resources-v1-LineType)

- [resources/v1/marker_instance.proto](#resources_v1_marker_instance-proto)
    - [MarkerInstance](#resources-v1-MarkerInstance)
    - [MarkerInstances](#resources-v1-MarkerInstances)

    - [MarkerType](#resources-v1-MarkerType)

- [resources/v1/robot_definition.proto](#resources_v1_robot_definition-proto)
    - [DefaultRobotSkill](#resources-v1-DefaultRobotSkill)
    - [RobotDefinition](#resources-v1-RobotDefinition)
    - [RobotDefinitions](#resources-v1-RobotDefinitions)

    - [RobotType](#resources-v1-RobotType)

- [robot/v1/robot_io_catalog.proto](#robot_v1_robot_io_catalog-proto)
    - [RobotIORegisterKind](#robot-v1-RobotIORegisterKind)

- [resources/v1/robot_adapter_definition.proto](#resources_v1_robot_adapter_definition-proto)
    - [RobotAdapterDefinition](#resources-v1-RobotAdapterDefinition)
    - [RobotAdapterDefinitions](#resources-v1-RobotAdapterDefinitions)

- [resources/v1/robot_instance.proto](#resources_v1_robot_instance-proto)
    - [RobotInstance](#resources-v1-RobotInstance)
    - [RobotInstances](#resources-v1-RobotInstances)

- [resources/v1/station_definition.proto](#resources_v1_station_definition-proto)
    - [StationDefinition](#resources-v1-StationDefinition)
    - [StationDefinitions](#resources-v1-StationDefinitions)

    - [StationStatus](#resources-v1-StationStatus)
    - [StationType](#resources-v1-StationType)

- [resources/v1/tool_definition.proto](#resources_v1_tool_definition-proto)
    - [ToolDefinition](#resources-v1-ToolDefinition)
    - [ToolDefinitions](#resources-v1-ToolDefinitions)

    - [ToolType](#resources-v1-ToolType)

- [resources/v1/tool_instance.proto](#resources_v1_tool_instance-proto)
    - [ToolInstance](#resources-v1-ToolInstance)
    - [ToolInstances](#resources-v1-ToolInstances)

- [resources/v1/worker_definition.proto](#resources_v1_worker_definition-proto)
    - [WorkerDefinition](#resources-v1-WorkerDefinition)
    - [WorkerDefinitions](#resources-v1-WorkerDefinitions)

    - [EditPermission](#resources-v1-EditPermission)
    - [Handedness](#resources-v1-Handedness)
    - [InteractionSide](#resources-v1-InteractionSide)
    - [TextSizePreference](#resources-v1-TextSizePreference)
    - [WorkerRole](#resources-v1-WorkerRole)

- [robot/v1/end_effector.proto](#robot_v1_end_effector-proto)
    - [EndEffectorStateMessage](#robot-v1-EndEffectorStateMessage)

- [robot/v1/jointstate.proto](#robot_v1_jointstate-proto)
    - [JointStateMessage](#robot-v1-JointStateMessage)

- [robot/v1/path.proto](#robot_v1_path-proto)
    - [PathMessage](#robot-v1-PathMessage)

- [robot/v1/popup.proto](#robot_v1_popup-proto)
    - [RobotHidePopupRequest](#robot-v1-RobotHidePopupRequest)
    - [RobotShowPopupRequest](#robot-v1-RobotShowPopupRequest)

- [robot/v1/program_state.proto](#robot_v1_program_state-proto)
    - [ProgramStateMessage](#robot-v1-ProgramStateMessage)

    - [ProgramState](#robot-v1-ProgramState)

- [robot/v1/program_state_request.proto](#robot_v1_program_state_request-proto)
    - [AcknowledgeRobot](#robot-v1-AcknowledgeRobot)
    - [ProgramStateRequest](#robot-v1-ProgramStateRequest)
    - [RobotFreeDriveRequest](#robot-v1-RobotFreeDriveRequest)

- [robot/v1/robot_controller_status.proto](#robot_v1_robot_controller_status-proto)
    - [RobotControllerStatusMessage](#robot-v1-RobotControllerStatusMessage)

    - [RobotControlAuthority](#robot-v1-RobotControlAuthority)
    - [RobotMode](#robot-v1-RobotMode)
    - [RobotOperationalMode](#robot-v1-RobotOperationalMode)
    - [RobotSafetyStatus](#robot-v1-RobotSafetyStatus)

- [robot/v1/robot_io.proto](#robot_v1_robot_io-proto)
    - [RobotIOCommand](#robot-v1-RobotIOCommand)
    - [RobotIOSignalValue](#robot-v1-RobotIOSignalValue)
    - [RobotIOState](#robot-v1-RobotIOState)

- [robot/v1/robot_state.proto](#robot_v1_robot_state-proto)
    - [RobotStateMessage](#robot-v1-RobotStateMessage)

    - [RobotState](#robot-v1-RobotState)

- [robot/v1/robot_visibility.proto](#robot_v1_robot_visibility-proto)
    - [RobotVisibilityMessage](#robot-v1-RobotVisibilityMessage)

- [robot/v1/tcp.proto](#robot_v1_tcp-proto)
    - [TcpMessage](#robot-v1-TcpMessage)

- [robot/v1/waypoints.proto](#robot_v1_waypoints-proto)
    - [WaypointMessage](#robot-v1-WaypointMessage)
    - [WaypointsMessage](#robot-v1-WaypointsMessage)

- [runtime/v1/actor_assignment.proto](#runtime_v1_actor_assignment-proto)
    - [ActorAssignment](#runtime-v1-ActorAssignment)
    - [ActorAssignments](#runtime-v1-ActorAssignments)
    - [TaskActorAssignmentStatus](#runtime-v1-TaskActorAssignmentStatus)

    - [TaskActorAssignmentReason](#runtime-v1-TaskActorAssignmentReason)
    - [TaskActorAssignmentState](#runtime-v1-TaskActorAssignmentState)

- [runtime/v1/actor_availability.proto](#runtime_v1_actor_availability-proto)
    - [ActorAvailabilities](#runtime-v1-ActorAvailabilities)
    - [ActorAvailability](#runtime-v1-ActorAvailability)
    - [ActorLocation](#runtime-v1-ActorLocation)

    - [ActorAvailabilitySource](#runtime-v1-ActorAvailabilitySource)
    - [ActorAvailabilityStatus](#runtime-v1-ActorAvailabilityStatus)

- [runtime/v1/actor_availability_requests.proto](#runtime_v1_actor_availability_requests-proto)
    - [ActorAvailabilityOverrideClearRequest](#runtime-v1-ActorAvailabilityOverrideClearRequest)
    - [ActorAvailabilityOverrideRequest](#runtime-v1-ActorAvailabilityOverrideRequest)
    - [ActorAvailabilityReportRequest](#runtime-v1-ActorAvailabilityReportRequest)

- [runtime/v1/execution_evidence.proto](#runtime_v1_execution_evidence-proto)
    - [EvidenceFact](#runtime-v1-EvidenceFact)
    - [ExecutionEvidence](#runtime-v1-ExecutionEvidence)
    - [ExecutionEvidences](#runtime-v1-ExecutionEvidences)

- [runtime/v1/process_run.proto](#runtime_v1_process_run-proto)
    - [ProcessRun](#runtime-v1-ProcessRun)
    - [ProcessRun.PartDefinitionRevisionsEntry](#runtime-v1-ProcessRun-PartDefinitionRevisionsEntry)
    - [ProcessRuns](#runtime-v1-ProcessRuns)
    - [RunParameter](#runtime-v1-RunParameter)

    - [ProcessRunState](#runtime-v1-ProcessRunState)

- [runtime/v1/runtime_restriction.proto](#runtime_v1_runtime_restriction-proto)
    - [RuntimeRestriction](#runtime-v1-RuntimeRestriction)

    - [RestrictionType](#runtime-v1-RestrictionType)

- [runtime/v1/process_requests.proto](#runtime_v1_process_requests-proto)
    - [CandidateActorEvaluation](#runtime-v1-CandidateActorEvaluation)
    - [ProcessLoadRequest](#runtime-v1-ProcessLoadRequest)
    - [ProcessLoadResult](#runtime-v1-ProcessLoadResult)
    - [ProcessRunIssue](#runtime-v1-ProcessRunIssue)
    - [ProcessRunPrecheckResult](#runtime-v1-ProcessRunPrecheckResult)
    - [TaskFeasibility](#runtime-v1-TaskFeasibility)
    - [TaskToolProvision](#runtime-v1-TaskToolProvision)

    - [AllocationStrategy](#runtime-v1-AllocationStrategy)
    - [ProcessLoadFailure](#runtime-v1-ProcessLoadFailure)
    - [ProcessLoadStatus](#runtime-v1-ProcessLoadStatus)
    - [ProcessLoadStrategy](#runtime-v1-ProcessLoadStrategy)
    - [ProcessRunIssueSeverity](#runtime-v1-ProcessRunIssueSeverity)
    - [ProcessRunPrecheckStatus](#runtime-v1-ProcessRunPrecheckStatus)
    - [RequirementImportance](#runtime-v1-RequirementImportance)

- [runtime/v1/process_run_definitions.proto](#runtime_v1_process_run_definitions-proto)
    - [ProcessRunDefinitions](#runtime-v1-ProcessRunDefinitions)
    - [ProcessRunDefinitionsRequest](#runtime-v1-ProcessRunDefinitionsRequest)

    - [ProcessRunDefinitionsSource](#runtime-v1-ProcessRunDefinitionsSource)

- [runtime/v1/runtime_requests.proto](#runtime_v1_runtime_requests-proto)
    - [ProcessAbortRequest](#runtime-v1-ProcessAbortRequest)
    - [SequenceCompleteRequest](#runtime-v1-SequenceCompleteRequest)
    - [SequenceReassignRequest](#runtime-v1-SequenceReassignRequest)
    - [TaskProgressUpdate](#runtime-v1-TaskProgressUpdate)
    - [TaskReassignRequest](#runtime-v1-TaskReassignRequest)
    - [TaskStateChangeRequest](#runtime-v1-TaskStateChangeRequest)

    - [TaskProgressPhase](#runtime-v1-TaskProgressPhase)
    - [TaskStateRequest](#runtime-v1-TaskStateRequest)

- [runtime/v1/sequence_run.proto](#runtime_v1_sequence_run-proto)
    - [SequenceRun](#runtime-v1-SequenceRun)
    - [SequenceRuns](#runtime-v1-SequenceRuns)

    - [SequenceRunState](#runtime-v1-SequenceRunState)

- [runtime/v1/task_run.proto](#runtime_v1_task_run-proto)
    - [TaskRun](#runtime-v1-TaskRun)
    - [TaskRuns](#runtime-v1-TaskRuns)
    - [TaskRuntimeBinding](#runtime-v1-TaskRuntimeBinding)

    - [TaskRunState](#runtime-v1-TaskRunState)

- [runtime/v1/validation_result.proto](#runtime_v1_validation_result-proto)
    - [ValidationResult](#runtime-v1-ValidationResult)

    - [ValidationStatus](#runtime-v1-ValidationStatus)

- [seed/v1/seed.proto](#seed_v1_seed-proto)
    - [Seed](#seed-v1-Seed)

- [seed/v1/seed_file.proto](#seed_v1_seed_file-proto)
    - [SeedFile](#seed-v1-SeedFile)
    - [SeedFiles](#seed-v1-SeedFiles)

- [seed/v1/seed_request.proto](#seed_v1_seed_request-proto)
    - [LoadSeedRequest](#seed-v1-LoadSeedRequest)
    - [SaveSeedRequest](#seed-v1-SaveSeedRequest)

    - [SaveSeedEntity](#seed-v1-SaveSeedEntity)

- [service/v1/ar_client.proto](#service_v1_ar_client-proto)
    - [ARClientMessage](#service-v1-ARClientMessage)

    - [ARClientRole](#service-v1-ARClientRole)

- [service/v1/server.proto](#service_v1_server-proto)
    - [ServerHeartbeat](#service-v1-ServerHeartbeat)
    - [ServerInfo](#service-v1-ServerInfo)

- [service/v1/status.proto](#service_v1_status-proto)
    - [ServiceStatus](#service-v1-ServiceStatus)

    - [Status](#service-v1-Status)

- [service/v1/storage.proto](#service_v1_storage-proto)
    - [StorageClearRequest](#service-v1-StorageClearRequest)
    - [StorageCollectGarbageRequest](#service-v1-StorageCollectGarbageRequest)
    - [StorageCollectGarbageResult](#service-v1-StorageCollectGarbageResult)
    - [StorageDumpRequest](#service-v1-StorageDumpRequest)
    - [StorageDumpResult](#service-v1-StorageDumpResult)
    - [StorageDumpResult.EntityCountsEntry](#service-v1-StorageDumpResult-EntityCountsEntry)
    - [StorageInfo](#service-v1-StorageInfo)
    - [StorageInfo.EntityCountsEntry](#service-v1-StorageInfo-EntityCountsEntry)
    - [StorageLoadRequest](#service-v1-StorageLoadRequest)
    - [StorageObject](#service-v1-StorageObject)
    - [StorageSeedRecord](#service-v1-StorageSeedRecord)

- [Scalar Value Types](#scalar-value-types)



<a name="validation_v1_predefined_string_rules-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## validation/v1/predefined_string_rules.proto







<a name="validation_v1_predefined_string_rules-proto-extensions"></a>

### File-level Extensions
| Extension | Type | Base | Number | Description |
| --------- | ---- | ---- | ------ | ----------- |
| action_definition_id_component | bool | .buf.validate.StringRules | 10045 |  |
| action_id_component | bool | .buf.validate.StringRules | 10041 |  |
| actor_assignment_id_component | bool | .buf.validate.StringRules | 100039 |  |
| actor_availability_id_component | bool | .buf.validate.StringRules | 100038 |  |
| adapter_type_component | bool | .buf.validate.StringRules | 10052 |  |
| ar_config_binding_id_component | bool | .buf.validate.StringRules | 100029 |  |
| ar_config_id_component | bool | .buf.validate.StringRules | 10002 |  |
| ar_config_instance_id_component | bool | .buf.validate.StringRules | 100030 |  |
| ar_input_slot_id_component | bool | .buf.validate.StringRules | 100031 |  |
| asset_adapter_definition_id_component | bool | .buf.validate.StringRules | 10051 |  |
| asset_definition_id_component | bool | .buf.validate.StringRules | 10006 |  |
| asset_instance_id_component | bool | .buf.validate.StringRules | 10007 |  |
| cell_id_component | bool | .buf.validate.StringRules | 10023 |  |
| container_definition_id_component | bool | .buf.validate.StringRules | 10025 |  |
| container_instance_id_component | bool | .buf.validate.StringRules | 100026 |  |
| device_id_component | bool | .buf.validate.StringRules | 100036 |  |
| environment_id_component | bool | .buf.validate.StringRules | 10008 |  |
| execution_evidence_id_component | bool | .buf.validate.StringRules | 10048 |  |
| feedback_definition_id_component | bool | .buf.validate.StringRules | 10046 |  |
| feedback_id_component | bool | .buf.validate.StringRules | 10040 |  |
| fixture_id_component | bool | .buf.validate.StringRules | 10014 |  |
| function_definition_id_component | bool | .buf.validate.StringRules | 10047 |  |
| function_id_component | bool | .buf.validate.StringRules | 10042 |  |
| image_asset_id_component | bool | .buf.validate.StringRules | 100034 |  |
| issue_reference_component | bool | .buf.validate.StringRules | 10054 | An issue reference such as &#34;cobotar/HoloCobotAR#25&#34;, or empty. |
| key_component | bool | .buf.validate.StringRules | 10044 |  |
| line_id_component | bool | .buf.validate.StringRules | 10024 |  |
| marker_id_component | bool | .buf.validate.StringRules | 10013 |  |
| model_asset_id_component | bool | .buf.validate.StringRules | 100032 |  |
| model_id_component | bool | .buf.validate.StringRules | 10001 |  |
| name_component | bool | .buf.validate.StringRules | 10000 |  |
| not_blank | bool | .buf.validate.StringRules | 10049 |  |
| part_definition_id_component | bool | .buf.validate.StringRules | 10009 |  |
| part_family_id_component | bool | .buf.validate.StringRules | 10053 |  |
| part_instance_id_component | bool | .buf.validate.StringRules | 10010 |  |
| presentation_strategy_id_component | bool | .buf.validate.StringRules | 10043 |  |
| process_recipe_id_component | bool | .buf.validate.StringRules | 10020 |  |
| process_run_id_component | bool | .buf.validate.StringRules | 10017 |  |
| product_id_component | bool | .buf.validate.StringRules | 100028 |  |
| property_definition_id_component | bool | .buf.validate.StringRules | 10003 |  |
| property_instance_id_component | bool | .buf.validate.StringRules | 10035 |  |
| robot_adapter_definition_id_component | bool | .buf.validate.StringRules | 10050 |  |
| robot_definition_id_component | bool | .buf.validate.StringRules | 10004 |  |
| robot_instance_id_component | bool | .buf.validate.StringRules | 10005 |  |
| sequence_definition_id_component | bool | .buf.validate.StringRules | 10021 |  |
| sequence_run_id_component | bool | .buf.validate.StringRules | 10018 |  |
| sidecar_asset_id_component | bool | .buf.validate.StringRules | 100033 |  |
| skill_id_component | bool | .buf.validate.StringRules | 10016 |  |
| station_id_component | bool | .buf.validate.StringRules | 10015 |  |
| task_definition_id_component | bool | .buf.validate.StringRules | 10022 |  |
| task_run_id_component | bool | .buf.validate.StringRules | 10019 |  |
| tool_definition_id_component | bool | .buf.validate.StringRules | 10011 |  |
| tool_instance_id_component | bool | .buf.validate.StringRules | 10012 |  |
| worker_id_component | bool | .buf.validate.StringRules | 100027 |  |
| zone_id_component | bool | .buf.validate.StringRules | 100037 |  |







<a name="ar_v1_provenance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/provenance.proto



<a name="ar-v1-ARContentProvenance"></a>

### ARContentProvenance
Describes ownership and adaptive lifecycle semantics for AR content.

Valid states:
Origin	    Participation	  Meaning
Strategy	  Managed	        Automatically created/reconciled by strategy
Author	    Available	      Author owns it, resolver may use/adapt it within bounds
Author	    Fixed	          Normal authored content, resolver leaves it alone

source_strategy_id is populated only for STRATEGY-owned content.

The following state diagram should be possible:
                   ┌──────────────────────┐
                   │ STRATEGY / MANAGED   │
                   └──────────┬───────────┘
                              │
                     &#34;Take ownership&#34;
                              │
                              ▼
                   ┌──────────────────────┐
             ┌────&gt;│ AUTHOR / AVAILABLE   │
             │     └──────────┬───────────┘
             │                │
         enable               │ disable
       adaptation             │ adaptation
             │                ▼
             │     ┌──────────────────────┐
             └─────│ AUTHOR / FIXED       │
                   └──────────────────────┘
Where the system might have to create/delete {Strategy, Managed} when moving between: {Author, Available} &lt;--&gt; {Author, Fixed}


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| origin | [ARContentOrigin](#ar-v1-ARContentOrigin) |  |  |
| participation | [AdaptiveParticipation](#ar-v1-AdaptiveParticipation) |  |  |
| source_strategy_id | [string](#string) |  |  |








<a name="ar-v1-ARContentOrigin"></a>

### ARContentOrigin


| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_CONTENT_ORIGIN_UNSPECIFIED | 0 |  |
| AR_CONTENT_ORIGIN_AUTHOR | 1 | Created and owned by an AR author. |
| AR_CONTENT_ORIGIN_STRATEGY | 2 | Created by PresentationStrategy reconciliation. |



<a name="ar-v1-AdaptiveParticipation"></a>

### AdaptiveParticipation


| Name | Number | Description |
| ---- | ------ | ----------- |
| ADAPTIVE_PARTICIPATION_UNSPECIFIED | 0 |  |
| ADAPTIVE_PARTICIPATION_FIXED | 1 | Ordinary authored content. The adaptive resolver must not select, configure, replace, or remove this entity. |
| ADAPTIVE_PARTICIPATION_AVAILABLE | 2 | Author-owned content that may be selected/configured by the active PresentationStrategy, subject to its adaptation envelope. |
| ADAPTIVE_PARTICIPATION_MANAGED | 3 | Strategy-owned content whose lifecycle is controlled by reconciliation. |










<a name="common_v1_actor-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/actor.proto



<a name="common-v1-ActorRef"></a>

### ActorRef



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| kind | [ActorKind](#common-v1-ActorKind) |  |  |
| actor_id | [string](#string) |  | worker_definition_id or robot_instance_id |








<a name="common-v1-ActorKind"></a>

### ActorKind


| Name | Number | Description |
| ---- | ------ | ----------- |
| ACTOR_KIND_UNSPECIFIED | 0 |  |
| ACTOR_KIND_HUMAN | 1 |  |
| ACTOR_KIND_ROBOT | 2 |  |
| ACTOR_KIND_HYBRID | 3 |  |










<a name="capability_v1_actor_skill-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/actor_skill.proto



<a name="capability-v1-ActorSkill"></a>

### ActorSkill
ActorSkill stores the current operational summary of one skill for one actor.

It is intentionally a fast, runtime-friendly summary layer rather than a full
audit log. Runtime planners/loaders should use this message to determine
whether an actor is:
- allowed
- restricted
- expired

ExecutionEvidence and training/certification events are expected to update
this summary over time.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| skill_id | [string](#string) |  |  |
| level | [SkillLevel](#capability-v1-SkillLevel) |  |  |
| status | [SkillStatus](#capability-v1-SkillStatus) |  |  |
| confidence_score | [float](#float) |  | Optional derived confidence/proficiency score in [0,1]. |
| stats | [SkillEvidenceStats](#capability-v1-SkillEvidenceStats) |  | Aggregated evidence summary used for fast runtime decisions. |
| last_training_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Most recent training/refresher event relevant to this skill. |
| last_certified_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Most recent formal certification/re-certification event. |
| valid_until | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Explicit validity limit if known, otherwise policy-derived. |
| validity_policy | [ValidityPolicyRef](#capability-v1-ValidityPolicyRef) |  | Policy currently used to evaluate status/validity. |
| reasons | [SkillInvalidityReason](#capability-v1-SkillInvalidityReason) | repeated |  |
| next_actions | [SkillNextAction](#capability-v1-SkillNextAction) | repeated |  |






<a name="capability-v1-ActorSkills"></a>

### ActorSkills



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ActorSkill](#capability-v1-ActorSkill) | repeated |  |






<a name="capability-v1-SkillEvidenceStats"></a>

### SkillEvidenceStats
SkillEvidenceStats is a lightweight aggregated summary of recent evidence
relevant to one actor &#43; one skill.

This is intended for fast runtime decisions and policy evaluation. It is
typically derived from underlying execution evidence and training/certification
events rather than being treated as the primary source of truth.

The effective aggregation window is policy-dependent. For example, a policy
may consider only the last N executions, the last N days, or all evidence
since the most recent certification.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| success_count | [int32](#int32) |  | Aggregated successful executions/evidence in the active evaluation window. |
| failure_count | [int32](#int32) |  | Aggregated failed executions/evidence in the active evaluation window. |
| last_success_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| last_failure_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| last_activity_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| rolling_success_rate | [float](#float) |  | Optional derived metric in [0,1]. |






<a name="capability-v1-ValidityPolicyRef"></a>

### ValidityPolicyRef
ValidityPolicyRef identifies the policy definition and version currently used
to derive validity, degradation, and recovery behavior for this actor skill.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| policy_id | [string](#string) |  |  |
| version | [string](#string) |  |  |








<a name="capability-v1-SkillInvalidityReason"></a>

### SkillInvalidityReason
SkillInvalidityReason explains why an actor skill is currently restricted,
expired, or otherwise not fully valid.

These reasons are intended to be stable, machine-readable summary codes that
can be shown in UI, used in loaders/runtime checks, and derived from evidence,
policy evaluation, or engineering-change events.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SKILL_INVALIDITY_REASON_UNSPECIFIED | 0 |  |
| SKILL_INVALIDITY_REASON_INACTIVITY | 1 | The skill has degraded due to lack of recent practice or evidence of use.

Typical examples: - no executions in the active policy window - no recent successful evidence for the skill |
| SKILL_INVALIDITY_REASON_FAILURE_RATE | 2 | The skill is restricted or invalid because observed failure rate or quality performance exceeded the allowed threshold.

Typical examples: - too many failed executions in the recent window - too many out-of-tolerance results - too many inspection failures or retries |
| SKILL_INVALIDITY_REASON_POLICY_EXPIRED | 3 | The governing validity/certification policy has expired the skill based on time or other policy-defined rules.

Typical examples: - certification period elapsed - revalidation deadline passed |
| SKILL_INVALIDITY_REASON_ENGINEERING_CHANGE | 4 | The skill has been invalidated because a relevant engineering or process change means previous validation/training can no longer be trusted.

Typical examples: - tool model or capability changed - torque/program parameters changed - product revision changed - robot program or fixture configuration changed |



<a name="capability-v1-SkillLevel"></a>

### SkillLevel
Alternative categories:
AWARE: Understands concept
ASSISTED: Can perform with guidance
COMPETENT: Can perform independently
EXPERT: Can troubleshoot and optimize
CERTIFIED: Officially qualified

| Name | Number | Description |
| ---- | ------ | ----------- |
| SKILL_LEVEL_UNSPECIFIED | 0 |  |
| SKILL_LEVEL_NOT_ALLOWED | 1 | Human: Untrained, Robot: Not programmed |
| SKILL_LEVEL_ASSISTED | 2 | Human: AR-guided, Robot: Supervised execution |
| SKILL_LEVEL_QUALIFIED | 3 | Human: Certified operator, Robot: validated program |
| SKILL_LEVEL_EXPERT | 4 | Human: Technician, Robot: Optimized &amp; adaptive |
| SKILL_LEVEL_AUTHORITY | 5 | Human: Trainer, Robot: Self-adjusting |



<a name="capability-v1-SkillNextAction"></a>

### SkillNextAction
SkillNextAction describes the recommended next action needed to restore,
strengthen, or safely compensate for a restricted/expired skill.

These actions are intended to be stable, machine-readable guidance codes that
can be surfaced in UI and used by operational workflows.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SKILL_NEXT_ACTION_UNSPECIFIED | 0 |  |
| SKILL_NEXT_ACTION_MICRO_TRAINING | 1 | A short targeted intervention is recommended before normal independent use.

Typical examples: - brief AR-guided walkthrough - quick reminder of the critical steps - short digital refresher module |
| SKILL_NEXT_ACTION_REFRESHER_TRAINING | 2 | A broader retraining session is recommended because the skill has degraded beyond what a short intervention should address.

Typical examples: - instructor-led refresher - extended guided practice - retraining on updated process/tooling |
| SKILL_NEXT_ACTION_RE_CERTIFICATION | 3 | Formal re-certification or re-validation is required before the skill can return to normal unrestricted use.

Typical examples: - certification renewal - formal competency check - validated robot/program re-approval |
| SKILL_NEXT_ACTION_EXTRA_VALIDATION_REQUIRED | 4 | Additional runtime validation must be performed before or during task execution to safely use the skill in its current state.

Typical examples: - second check required - vision/tool confirmation required - extra verification step before completion |
| SKILL_NEXT_ACTION_SUPERVISOR_APPROVAL_REQUIRED | 5 | Supervisor or responsible authority approval is required before the actor may execute tasks relying on this skill.

Typical examples: - technician sign-off - team lead approval - engineering approval for temporary restricted use |



<a name="capability-v1-SkillStatus"></a>

### SkillStatus
SkillStatus describes the current usability of an actor&#39;s skill.

The status is operational and should be interpreted together with the
associated policy, validity timestamps, and any derived restrictions.

Typical semantics:
- ACTIVE      -&gt; skill is fully usable
- RESTRICTED  -&gt; skill is usable, but only under additional runtime
                 safeguards such as AR guidance, extra validation,
                 supervision, or other assistance
- EXPIRED     -&gt; skill is no longer valid and must not be used

Loaders and runtime planners should therefore treat:
- ACTIVE     -&gt; feasible
- RESTRICTED -&gt; feasible with restrictions
- EXPIRED    -&gt; infeasible

| Name | Number | Description |
| ---- | ------ | ----------- |
| SKILL_STATUS_UNSPECIFIED | 0 |  |
| SKILL_STATUS_ACTIVE | 1 | Skill is valid and can be used normally. |
| SKILL_STATUS_RESTRICTED | 2 | Skill is allowed but restricted. The actor may perform the task but additional safeguards

Examples: - AR guidance required - manual confirmation required - second check required - supervisor approval required |
| SKILL_STATUS_EXPIRED | 3 | Skill is no longer valid and cannot be used. |










<a name="common_v1_key_value_constraint-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/key_value_constraint.proto



<a name="common-v1-KeyValueConstraint"></a>

### KeyValueConstraint



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| op | [ConstraintOperator](#common-v1-ConstraintOperator) |  |  |
| value | [string](#string) |  |  |
| values | [string](#string) | repeated |  |








<a name="common-v1-ConstraintOperator"></a>

### ConstraintOperator


| Name | Number | Description |
| ---- | ------ | ----------- |
| CONSTRAINT_OPERATOR_UNSPECIFIED | 0 |  |
| CONSTRAINT_OPERATOR_EQ | 1 |  |
| CONSTRAINT_OPERATOR_NEQ | 2 |  |
| CONSTRAINT_OPERATOR_GT | 3 |  |
| CONSTRAINT_OPERATOR_GTE | 4 |  |
| CONSTRAINT_OPERATOR_LT | 5 |  |
| CONSTRAINT_OPERATOR_LTE | 6 |  |
| CONSTRAINT_OPERATOR_IN | 7 |  |
| CONSTRAINT_OPERATOR_NOT_IN | 8 |  |










<a name="capability_v1_skill_requirement-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/skill_requirement.proto



<a name="capability-v1-SkillRequirement"></a>

### SkillRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| skill_id | [string](#string) |  |  |
| minimum_level | [SkillLevel](#capability-v1-SkillLevel) |  |  |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated |  |















<a name="ar_v1_action-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/action.proto



<a name="ar-v1-ActionAddMessage"></a>

### ActionAddMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| config_id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| action_definition_id | [string](#string) |  |  |
| robot_property_id | [string](#string) |  | If required, this should point to a property definition of type ROBOT |
| activating_property_id | [string](#string) |  | Optional (but highly recommended), this should point to a property definition of type BOOL |
| eligibility_requirements | [capability.v1.SkillRequirement](#capability-v1-SkillRequirement) | repeated |  |






<a name="ar-v1-ActionMessage"></a>

### ActionMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| action_definition_id | [string](#string) |  |  |
| eligibility_requirements | [capability.v1.SkillRequirement](#capability-v1-SkillRequirement) | repeated |  |
| config_id | [string](#string) |  |  |
| provenance | [ARContentProvenance](#ar-v1-ARContentProvenance) |  |  |






<a name="ar-v1-ActionMessages"></a>

### ActionMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ActionMessage](#ar-v1-ActionMessage) | repeated |  |






<a name="ar-v1-ActionUpdateMessage"></a>

### ActionUpdateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| eligibility_requirements | [capability.v1.SkillRequirement](#capability-v1-SkillRequirement) | repeated |  |
| participation | [AdaptiveParticipation](#ar-v1-AdaptiveParticipation) |  |  |






<a name="ar-v1-RequestActionOwnership"></a>

### RequestActionOwnership
Request action ownership.
Only possible to be called on a STRATEGY/MANAGED action.
It will result in AUTHOR/AVAILABLE.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |








<a name="ar-v1-ActionType"></a>

### ActionType


| Name | Number | Description |
| ---- | ------ | ----------- |
| ACTION_TYPE_UNSPECIFIED | 0 |  |
| ACTION_TYPE_TASK_COMPLETE | 10 | Marks a task as complete. |
| ACTION_TYPE_TASK_UNDO | 11 | Reverts the most recent state-changing operation on a task. |
| ACTION_TYPE_TASK_ASSIGN | 12 | Assigns a task to an actor. |
| ACTION_TYPE_TASK_ASSIGN_NEXT | 13 | Assigns the next available actor to a task. |
| ACTION_TYPE_TASK_HIGHLIGHT | 14 | Requests that a task be visually emphasized. |
| ACTION_TYPE_TASK_HELP | 15 | Requests help for a task. |
| ACTION_TYPE_TASK_IN_PROGRESS | 16 | Marks a task as being in progress. |
| ACTION_TYPE_TASK_MORE_ASSISTANCE | 17 | Requests more assistance for a task. |
| ACTION_TYPE_TASK_LESS_ASSISTANCE | 18 | Requests less assistance for a task. |
| ACTION_TYPE_ROBOT_PLAY_PAUSE | 50 | Toggles robot execution between playing and paused. |
| ACTION_TYPE_ROBOT_ACKNOWLEDGE | 51 | Acknowledges a robot notification or request. |
| ACTION_TYPE_ROBOT_FREE_DRIVE | 52 | Enables or disables the robot&#39;s free-drive mode. |
| ACTION_TYPE_ROBOT_BEGIN_COLLABORATE | 53 | Starts a collaborative robot operation. |
| ACTION_TYPE_ROBOT_END_COLLABORATE | 54 | Ends a collaborative robot operation. |
| ACTION_TYPE_ROBOT_CONFIGURABLE_INPUT | 55 | Activates a configured robot input. |










<a name="ar_v1_events-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/events.proto



<a name="ar-v1-ExchangeSupport"></a>

### ExchangeSupport



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| message | [ExchangeType](#ar-v1-ExchangeType) |  |  |
| rationale | [string](#string) |  | optional but super helpful for UI |






<a name="ar-v1-ExchangeType"></a>

### ExchangeType
ExchangeType represent a single &#39;event&#39; or exchange.

Example: robot motion
1) UI produces: { Command: ROBOT_START_STOP }
2) Planner produces: { Plan: ROBOT_PATH }
3) Driver publishes: { Telemetry: ROBOT_TCP }
4) System emits: { Event: ROBOT_STARTED_TASK }


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| command | [CommandType](#ar-v1-CommandType) |  | Requested intent (future) |
| event | [EventType](#ar-v1-EventType) |  | Confirmed fact (past) |
| telemetry | [TelemetryType](#ar-v1-TelemetryType) |  | Observed state (now) |
| plan | [PlanType](#ar-v1-PlanType) |  | Planned intent (future) |






<a name="ar-v1-HandlerRequirement"></a>

### HandlerRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| message | [ExchangeType](#ar-v1-ExchangeType) |  |  |
| cardinality | [HandlerCardinality](#ar-v1-HandlerCardinality) |  |  |
| rationale | [string](#string) |  | optional but super helpful for UI |






<a name="ar-v1-SupportedExchangesMessage"></a>

### SupportedExchangesMessage
Supported events is a list of all supported events in the current configuration
TODO: should this be a field of ARConfig?


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| exchanges | [ExchangeSupport](#ar-v1-ExchangeSupport) | repeated |  |








<a name="ar-v1-CommandType"></a>

### CommandType
Commands are intents, i.e. &#34;please do this&#34;. Example: Start/STOP from UI -&gt; Robot driver

| Name | Number | Description |
| ---- | ------ | ----------- |
| COMMAND_TYPE_UNSPECIFIED | 0 |  |
| COMMAND_TYPE_TASK_COMPLETE | 10 | Workflow/UI intent |
| COMMAND_TYPE_TASK_ASSIGN | 11 |  |
| COMMAND_TYPE_TASK_UNDO | 12 |  |
| COMMAND_TYPE_TASK_HIGHLIGHT | 13 |  |
| COMMAND_TYPE_TASK_HELP | 14 |  |
| COMMAND_TYPE_ROBOT_START_STOP | 100 | Robot control intent |
| COMMAND_TYPE_ROBOT_TOGGLE_FREE_DRIVE | 101 |  |
| COMMAND_TYPE_ROBOT_START_COLLABORATION | 102 |  |
| COMMAND_TYPE_ROBOT_STOP_COLLABORATION | 103 |  |
| COMMAND_TYPE_ROBOT_ACKNOWLEDGE | 104 |  |



<a name="ar-v1-EventType"></a>

### EventType
EventType: events are facts, i.e. &#34;this just happened&#34;.

It is intended for low-frequency events. One example could be WAYPOINT_REACHED contrary to TELEMETRY_ROBOT_TCP
Events must be grounded in actual events and not just because &#34;a prediction said so&#34;.

| Name | Number | Description |
| ---- | ------ | ----------- |
| EVENT_TYPE_UNSPECIFIED | 0 |  |
| EVENT_TYPE_PROCESS_COMPLETE | 10 | Workflow facts |
| EVENT_TYPE_SEQUENCE_COMPLETE | 11 |  |
| EVENT_TYPE_TASK_COMPLETE | 12 |  |
| EVENT_TYPE_ROBOT_WAYPOINT_REACHED | 100 |  |
| EVENT_TYPE_ROBOT_PLAN_STARTED | 130 |  |
| EVENT_TYPE_ROBOT_PLAN_CHANGED | 131 |  |
| EVENT_TYPE_ROBOT_PLAN_ABORTED | 132 |  |
| EVENT_TYPE_ROBOT_PLAN_COMPLETED | 133 |  |
| EVENT_TYPE_ROBOT_WAITING_FOR_ACKNOWLEDGE | 150 |  |
| EVENT_TYPE_ROBOT_WAITING_FOR_HELP | 151 |  |
| EVENT_TYPE_ROBOT_WAITING_TASK_RELEASE | 152 |  |



<a name="ar-v1-HandlerCardinality"></a>

### HandlerCardinality


| Name | Number | Description |
| ---- | ------ | ----------- |
| HANDLER_CARDINALITY_UNSPECIFIED | 0 |  |
| HANDLER_CARDINALITY_AT_LEAST_ONE | 1 |  |
| HANDLER_CARDINALITY_EXACTLY_ONE | 2 |  |
| HANDLER_CARDINALITY_AT_MOST_ONE | 3 |  |



<a name="ar-v1-PlanType"></a>

### PlanType
Plan is planned (or expected) future state.

| Name | Number | Description |
| ---- | ------ | ----------- |
| PLAN_TYPE_UNSPECIFIED | 0 |  |
| PLAN_TYPE_ROBOT_PATH | 100 | Planned path for the robot&#39;s next action(s) |
| PLAN_TYPE_ROBOT_JOINT_ANGLES | 101 | Planned joint angles for the robot&#39;s next action(s) |
| PLAN_TYPE_ROBOT_WAYPOINTS | 102 | Planned waypoints for the robot&#39;s next action(s) |
| PLAN_TYPE_ROBOT_ESTIMATED_COMPLETION | 123 |  |
| PLAN_TYPE_ROBOT_TASK_SEQUENCE | 124 |  |
| PLAN_TYPE_TASK_SEQUENCE | 200 |  |



<a name="ar-v1-TelemetryType"></a>

### TelemetryType
TelemetryType: telemetry is current state, i.e. &#34;here is my state&#34;
It is expected to be high-frequency updates or at least updates every time the state have changed

| Name | Number | Description |
| ---- | ------ | ----------- |
| TELEMETRY_TYPE_UNSPECIFIED | 0 |  |
| TELEMETRY_TYPE_ROBOT_TCP | 100 | Current TCP for the robot |
| TELEMETRY_TYPE_ROBOT_JOINT_ANGLES | 101 | Current joint angles for the robot |
| TELEMETRY_TYPE_ROBOT_FORCE_TORQUE | 102 | Current measured force/torque values |
| TELEMETRY_TYPE_ROBOT_STATE | 110 | Current robot state. Check robot.v1.robot_state.proto for actual values. |










<a name="ar_v1_execution_contract-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/execution_contract.proto



<a name="ar-v1-ExecutionContract"></a>

### ExecutionContract
ExecutionContract declares the runtime dependencies and exchanges required
to execute or render a built-in definition.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| require_agent | [bool](#bool) |  | The definition acts on, or shows, a robot: an instance needs a robot (its ROBOT property bound to a robot or a robot slot) when it&#39;s added. Feedback about tasks, parts, tools and places doesn&#39;t, even when a robot does the task (cobotar/Authoring#9). |
| require_frame | [bool](#bool) |  | An instance needs an anchor, the frame its location is relative to, when it&#39;s added. A definition that places itself at its subject (a part, a tool, a task&#39;s target) can do without one. |
| consumers_required | [ExchangeType](#ar-v1-ExchangeType) | repeated | Inputs the action expects to receive |
| consumers_optional | [ExchangeType](#ar-v1-ExchangeType) | repeated | Inputs that will enhance the action, but are not needed to function |
| required_handlers | [HandlerRequirement](#ar-v1-HandlerRequirement) | repeated | Events that MUST have at least one handler somewhere else in the system. |
| emits | [ExchangeType](#ar-v1-ExchangeType) | repeated | Outputs the action publishes |















<a name="common_v1_signal-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/signal.proto



<a name="common-v1-SignalCatalog"></a>

### SignalCatalog
SignalCatalog contains the effective signals exposed by one resource instance.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| resource_id | [string](#string) |  |  |
| signals | [SignalDefinition](#common-v1-SignalDefinition) | repeated |  |






<a name="common-v1-SignalDefinition"></a>

### SignalDefinition
SignalDefinition describes one stable, adapter-facing signal independently
of the transport or controller register that implements it.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| signal_id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| data_type | [SignalDataType](#common-v1-SignalDataType) |  |  |
| readable | [bool](#bool) |  |  |
| writable | [bool](#bool) |  |  |
| semantic | [SignalSemantic](#common-v1-SignalSemantic) |  |  |








<a name="common-v1-SignalDataType"></a>

### SignalDataType
SignalDataType is the value type exposed by a readable or writable signal.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SIGNAL_DATA_TYPE_UNSPECIFIED | 0 |  |
| SIGNAL_DATA_TYPE_BOOL | 1 |  |
| SIGNAL_DATA_TYPE_INT32 | 2 |  |
| SIGNAL_DATA_TYPE_DOUBLE | 3 |  |
| SIGNAL_DATA_TYPE_STRING | 4 |  |



<a name="common-v1-SignalSemantic"></a>

### SignalSemantic
SignalSemantic gives common resource signals a stable meaning independent of
the adapter-specific signal id. Unspecified is valid for non-standard signals.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SIGNAL_SEMANTIC_UNSPECIFIED | 0 |  |
| SIGNAL_SEMANTIC_ASSET_CAMERA_ACTIVE | 10 | Camera state formerly exposed as &#34;active&#34; and &#34;error_detected&#34; properties. |
| SIGNAL_SEMANTIC_ASSET_CAMERA_ERROR_DETECTED | 11 |  |
| SIGNAL_SEMANTIC_ASSET_LIGHT_RED | 20 | Stack-light outputs formerly exposed as &#34;red&#34;, &#34;yellow&#34;, and &#34;green&#34; properties. |
| SIGNAL_SEMANTIC_ASSET_LIGHT_YELLOW | 21 |  |
| SIGNAL_SEMANTIC_ASSET_LIGHT_GREEN | 22 |  |
| SIGNAL_SEMANTIC_ASSET_CONVEYOR_MOVING | 30 | Conveyor state formerly exposed as the &#34;moving&#34; property. |
| SIGNAL_SEMANTIC_ASSET_SENSOR_TRIGGERED | 40 | Generic sensor activation or detection state. |
| SIGNAL_SEMANTIC_ASSET_HMI_INSTRUCTIONS_VISIBLE | 50 | Whether an HMI is currently showing work instructions. |
| SIGNAL_SEMANTIC_ASSET_PART_FEEDER_READY | 60 | Part-feeder availability states. |
| SIGNAL_SEMANTIC_ASSET_PART_FEEDER_EMPTY | 61 |  |
| SIGNAL_SEMANTIC_ROBOT_ACKNOWLEDGE | 100 | Robot input that the robot program waits on to continue, e.g. after a worker confirmed a step, for an adapter that implements the ACKNOWLEDGE command by pulsing it, as the UR adapter does. It describes how the adapter implements the command; it is not a requirement (cobotar/Authoring#106). The adapter owns it, so it is readable but not writable by clients. |
| SIGNAL_SEMANTIC_ROBOT_FREE_DRIVE | 101 | Robot output that puts the robot in free drive while it is set, e.g. a digital output wired to a configurable input with the Freedrive action, or a register that the robot program watches, for an adapter that implements FREE_DRIVE_START and FREE_DRIVE_STOP by setting and clearing it. It describes how the adapter implements the commands; it is not a requirement (cobotar/Authoring#106). The adapter owns it, so it is readable but not writable by clients. |










<a name="resources_v1_asset_adapter-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/asset_adapter.proto



<a name="resources-v1-AssetAdapterCommandCapability"></a>

### AssetAdapterCommandCapability



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [AssetAdapterCommandType](#resources-v1-AssetAdapterCommandType) |  |  |






<a name="resources-v1-AssetAdapterInfoMessage"></a>

### AssetAdapterInfoMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| asset_id | [string](#string) |  |  |
| adapter_version | [string](#string) |  | Version of the adapter implementation, not the Protobuf API. |
| controller | [AssetControllerIdentity](#resources-v1-AssetControllerIdentity) |  | Identity actually reported by the connected asset controller. |
| capabilities_revision | [string](#string) |  | Deterministic fingerprint of adapter_definition_id and the effective signal catalog. |
| adapter_definition_id | [string](#string) |  | Static adapter capabilities selected by the asset definition. |
| signal_catalog | [common.v1.SignalCatalog](#common-v1-SignalCatalog) |  |  |






<a name="resources-v1-AssetAdapterTelemetryCapability"></a>

### AssetAdapterTelemetryCapability



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [AssetAdapterTelemetryType](#resources-v1-AssetAdapterTelemetryType) |  |  |
| frequency_hz | [double](#double) | optional | Publication rate guaranteed by the adapter definition. |






<a name="resources-v1-AssetControllerIdentity"></a>

### AssetControllerIdentity



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| manufacturer | [string](#string) |  |  |
| model | [string](#string) |  |  |
| serial_number | [string](#string) |  |  |
| controller_software_version | [string](#string) |  |  |








<a name="resources-v1-AssetAdapterCommandType"></a>

### AssetAdapterCommandType


| Name | Number | Description |
| ---- | ------ | ----------- |
| ASSET_ADAPTER_COMMAND_TYPE_UNSPECIFIED | 0 |  |
| ASSET_ADAPTER_COMMAND_TYPE_WRITE_SIGNALS | 1 |  |
| ASSET_ADAPTER_COMMAND_TYPE_TRIGGER | 2 |  |
| ASSET_ADAPTER_COMMAND_TYPE_START | 3 |  |
| ASSET_ADAPTER_COMMAND_TYPE_STOP | 4 |  |
| ASSET_ADAPTER_COMMAND_TYPE_RESET | 5 |  |
| ASSET_ADAPTER_COMMAND_TYPE_SET_SPEED | 6 |  |



<a name="resources-v1-AssetAdapterTelemetryType"></a>

### AssetAdapterTelemetryType


| Name | Number | Description |
| ---- | ------ | ----------- |
| ASSET_ADAPTER_TELEMETRY_TYPE_UNSPECIFIED | 0 |  |
| ASSET_ADAPTER_TELEMETRY_TYPE_STATE | 1 |  |
| ASSET_ADAPTER_TELEMETRY_TYPE_SIGNAL_STATE | 2 |  |
| ASSET_ADAPTER_TELEMETRY_TYPE_FAULT | 3 |  |
| ASSET_ADAPTER_TELEMETRY_TYPE_RESULT | 4 |  |










<a name="resources_v1_asset_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/asset_definition.proto



<a name="resources-v1-AssetDefinition"></a>

### AssetDefinition
TODO: add ToolRole or similar way to express capabilities?


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  | Name of the asset |
| icon | [string](#string) |  | Optional icon representing the asset |
| description | [string](#string) |  | Optional description of the asset |
| type | [AssetType](#resources-v1-AssetType) |  |  |
| model_id | [string](#string) |  |  |
| vision | [VisionCapability](#resources-v1-VisionCapability) |  |  |
| asset_adapter_definition_id | [string](#string) |  | Selects the static adapter implementation and capability contract used by every instance of this asset definition. |






<a name="resources-v1-AssetDefinitions"></a>

### AssetDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [AssetDefinition](#resources-v1-AssetDefinition) | repeated |  |






<a name="resources-v1-VisionCapability"></a>

### VisionCapability



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| supported_validation_modes | [ValidationMode](#resources-v1-ValidationMode) | repeated |  |
| supported_part_definition_ids | [string](#string) | repeated |  |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated |  |








<a name="resources-v1-AssetType"></a>

### AssetType


| Name | Number | Description |
| ---- | ------ | ----------- |
| ASSET_TYPE_UNSPECIFIED | 0 |  |
| ASSET_TYPE_CAMERA | 1 | Vision device used for inspection, guidance, or detection. |
| ASSET_TYPE_LIGHT | 2 | Lighting device such as ring light, spot light, or backlight. |
| ASSET_TYPE_CONVEYOR | 3 | Conveying device used to move workpieces or pallets between areas. |
| ASSET_TYPE_SENSOR | 4 | Generic sensor asset such as prox sensor, load cell, scanner, or IO sensor. |
| ASSET_TYPE_HMI | 5 | Human-machine interface such as touch panel, button box, or stack-light UI endpoint. |
| ASSET_TYPE_PART_FEEDER | 8 | Feeder/presentation device used to supply parts in a controlled way. |



<a name="resources-v1-ValidationMode"></a>

### ValidationMode


| Name | Number | Description |
| ---- | ------ | ----------- |
| VALIDATION_MODE_UNSPECIFIED | 0 |  |
| VALIDATION_MODE_PRESENCE_CHECK | 1 |  |
| VALIDATION_MODE_POSE_CHECK | 2 |  |
| VALIDATION_MODE_FASTENER_CHECK | 3 |  |
| VALIDATION_MODE_LABEL_CHECK | 4 |  |
| VALIDATION_MODE_SURFACE_CHECK | 5 |  |










<a name="robot_v1_robot_adapter-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/robot_adapter.proto



<a name="robot-v1-RobotAdapterCommandCapability"></a>

### RobotAdapterCommandCapability



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [RobotAdapterCommandType](#robot-v1-RobotAdapterCommandType) |  |  |






<a name="robot-v1-RobotAdapterInfoMessage"></a>

### RobotAdapterInfoMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| adapter_version | [string](#string) |  | Version of the adapter implementation, not the Protobuf API. |
| controller | [RobotControllerIdentity](#robot-v1-RobotControllerIdentity) |  | Identity actually reported by the connected controller. |
| capabilities_revision | [string](#string) |  | Deterministic fingerprint of adapter_definition_id and the effective signal catalog. |
| adapter_definition_id | [string](#string) |  | Static adapter capabilities selected by the robot definition. |
| signal_catalog | [common.v1.SignalCatalog](#common-v1-SignalCatalog) |  | Signals configured for this connected robot instance. |






<a name="robot-v1-RobotAdapterPlanCapability"></a>

### RobotAdapterPlanCapability



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [RobotAdapterPlanType](#robot-v1-RobotAdapterPlanType) |  |  |






<a name="robot-v1-RobotAdapterTelemetryCapability"></a>

### RobotAdapterTelemetryCapability



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [RobotAdapterTelemetryType](#robot-v1-RobotAdapterTelemetryType) |  |  |
| frequency_hz | [double](#double) | optional | Publication rate guaranteed by the adapter definition. |






<a name="robot-v1-RobotControllerIdentity"></a>

### RobotControllerIdentity



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| manufacturer | [string](#string) |  |  |
| model | [string](#string) |  |  |
| serial_number | [string](#string) |  |  |
| controller_software_version | [string](#string) |  |  |








<a name="robot-v1-RobotAdapterCommandType"></a>

### RobotAdapterCommandType
RobotAdapterCommandType is a command that an adapter definition offers. The
command is the capability: how the adapter implements it, e.g. an I/O signal
for ACKNOWLEDGE, is up to the adapter, and isn&#39;t required of the robot
(cobotar/Authoring#106).

| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_ADAPTER_COMMAND_TYPE_UNSPECIFIED | 0 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_PROGRAM_PLAY | 1 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_PROGRAM_PAUSE | 2 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_PROGRAM_STOP | 3 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_ACKNOWLEDGE | 10 | Lets the robot program continue a step it waits on, e.g. after a worker confirmed it. |
| ROBOT_ADAPTER_COMMAND_TYPE_SHOW_POPUP | 11 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_HIDE_POPUP | 12 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_LOAD_PROGRAM | 20 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_LOAD_INSTALLATION | 21 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_POWER_ON | 30 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_POWER_OFF | 31 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_BRAKE_RELEASE | 32 |  |
| ROBOT_ADAPTER_COMMAND_TYPE_FREE_DRIVE_START | 40 | Free drive: the robot can be moved by hand. START and STOP are idempotent, like PROGRAM_PLAY and PROGRAM_PAUSE. |
| ROBOT_ADAPTER_COMMAND_TYPE_FREE_DRIVE_STOP | 41 |  |



<a name="robot-v1-RobotAdapterPlanType"></a>

### RobotAdapterPlanType
RobotAdapterPlanType is a plan of the robot&#39;s next motion that an adapter
publishes, however it gets it (e.g. from the robot program).

| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_ADAPTER_PLAN_TYPE_UNSPECIFIED | 0 |  |
| ROBOT_ADAPTER_PLAN_TYPE_PATH | 1 | The TCP path of the next motion: plan.robot.path.{robot_instance_id}.{plan_id}. |
| ROBOT_ADAPTER_PLAN_TYPE_WAYPOINTS | 2 | The waypoints of the next motion. |
| ROBOT_ADAPTER_PLAN_TYPE_JOINT_ANGLES | 3 | The joint angles the robot will move to. |



<a name="robot-v1-RobotAdapterTelemetryType"></a>

### RobotAdapterTelemetryType


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_ADAPTER_TELEMETRY_TYPE_UNSPECIFIED | 0 |  |
| ROBOT_ADAPTER_TELEMETRY_TYPE_ROBOT_STATE | 1 |  |
| ROBOT_ADAPTER_TELEMETRY_TYPE_JOINT_STATE | 2 |  |
| ROBOT_ADAPTER_TELEMETRY_TYPE_TCP_POSE | 3 |  |
| ROBOT_ADAPTER_TELEMETRY_TYPE_TCP_WRENCH | 4 |  |
| ROBOT_ADAPTER_TELEMETRY_TYPE_IO_STATE | 5 |  |










<a name="resources_v1_resource_requirement-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/resource_requirement.proto



<a name="resources-v1-ConsumerResourceRequirement"></a>

### ConsumerResourceRequirement
ConsumerResourceRequirement attaches a capability requirement to the
consumer property that resolves to a robot or asset input slot.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| resource_property_key | [string](#string) |  |  |
| requirement | [ResourceRequirement](#resources-v1-ResourceRequirement) |  |  |






<a name="resources-v1-ResourceAssetTypeRequirement"></a>

### ResourceAssetTypeRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [AssetType](#resources-v1-AssetType) |  |  |






<a name="resources-v1-ResourceCommandRequirement"></a>

### ResourceCommandRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_command | [robot.v1.RobotAdapterCommandType](#robot-v1-RobotAdapterCommandType) |  |  |
| asset_command | [AssetAdapterCommandType](#resources-v1-AssetAdapterCommandType) |  |  |






<a name="resources-v1-ResourcePlanRequirement"></a>

### ResourcePlanRequirement
ResourcePlanRequirement asks for a plan of the robot&#39;s next motion, which the
robot&#39;s adapter definition lists in plans.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_plan | [robot.v1.RobotAdapterPlanType](#robot-v1-RobotAdapterPlanType) |  |  |






<a name="resources-v1-ResourceRequirement"></a>

### ResourceRequirement
ResourceRequirement describes one capability that a resource must provide.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| level | [ResourceRequirementLevel](#resources-v1-ResourceRequirementLevel) |  |  |
| command | [ResourceCommandRequirement](#resources-v1-ResourceCommandRequirement) |  |  |
| telemetry | [ResourceTelemetryRequirement](#resources-v1-ResourceTelemetryRequirement) |  |  |
| signal | [ResourceSignalRequirement](#resources-v1-ResourceSignalRequirement) |  |  |
| asset_type | [ResourceAssetTypeRequirement](#resources-v1-ResourceAssetTypeRequirement) |  |  |
| plan | [ResourcePlanRequirement](#resources-v1-ResourcePlanRequirement) |  |  |






<a name="resources-v1-ResourceRequirements"></a>

### ResourceRequirements
ResourceRequirements provides presence semantics when a repeated requirement
list is replaced by an update request. A present message with no items clears
the list; an absent message leaves it unchanged.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ResourceRequirement](#resources-v1-ResourceRequirement) | repeated |  |






<a name="resources-v1-ResourceSignalRequirement"></a>

### ResourceSignalRequirement
ResourceSignalRequirement selects a signal by stable id, common semantic,
or a property containing the configured signal id. With no selector, any
signal matching the data type and direction satisfies the requirement.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| data_type | [common.v1.SignalDataType](#common-v1-SignalDataType) |  | Required signal data type. UNSPECIFIED means any data type, and is only allowed when signal_id or signal_id_property_key selects the signal. |
| readable | [bool](#bool) |  |  |
| writable | [bool](#bool) |  |  |
| signal_id | [string](#string) |  |  |
| semantic | [common.v1.SignalSemantic](#common-v1-SignalSemantic) |  |  |
| signal_id_property_key | [string](#string) |  | PropertyTemplate.key whose configured STRING or ENUM value selects the signal for a concrete feedback, action, or function instance. Binding diagnostics replace this selector with the resolved signal_id before reporting it. An UNSPECIFIED data_type remains unspecified to mean any data type. |






<a name="resources-v1-ResourceTelemetryRequirement"></a>

### ResourceTelemetryRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_telemetry | [robot.v1.RobotAdapterTelemetryType](#robot-v1-RobotAdapterTelemetryType) |  |  |
| asset_telemetry | [AssetAdapterTelemetryType](#resources-v1-AssetAdapterTelemetryType) |  |  |
| minimum_frequency_hz | [double](#double) | optional | Minimum publication frequency needed by the consumer. When omitted, any frequency supplied by the adapter satisfies the requirement. |








<a name="resources-v1-ResourceRequirementLevel"></a>

### ResourceRequirementLevel
ResourceRequirementLevel says whether a consumer can still operate when a
resource capability is unavailable.

| Name | Number | Description |
| ---- | ------ | ----------- |
| RESOURCE_REQUIREMENT_LEVEL_UNSPECIFIED | 0 |  |
| RESOURCE_REQUIREMENT_LEVEL_REQUIRED | 1 |  |
| RESOURCE_REQUIREMENT_LEVEL_OPTIONAL | 2 |  |










<a name="ar_v1_input_slot-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/input_slot.proto



<a name="ar-v1-ARActorSelector"></a>

### ARActorSelector
ARActorSelector identifies the actor whose tasks are considered by a run
selector.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| current_worker | [bool](#bool) |  | Use the worker authenticated in the current AR application session. Because scalar presence is represented by a non-default value here, this field must be true when selected. |
| resource_slot_id | [string](#string) |  | Use the robot bound to another ROBOT input slot in the same AR config. The referenced slot must exist and have resource_type ROBOT; this cross-entity constraint must be checked by the application/backend. |






<a name="ar-v1-ARInputSlotAddMessage"></a>

### ARInputSlotAddMessage
ARInputSlotAddMessage creates a new config-owned input slot.

The source kind determines the generated property&#39;s value kind. If the source
kind must change later, prefer delete &#43; recreate. A run selector is a mutable
resolution policy and may be changed with ARInputSlotUpdateMessage.
Resource slots are always required; context slots are always optional.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| config_id | [string](#string) |  | Owning AR config to attach the new slot to. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| resource_type | [ARResourceSlotType](#ar-v1-ARResourceSlotType) |  | Use for slots that should be bound to a resource instance. |
| context_type | [ARContextSlotType](#ar-v1-ARContextSlotType) |  | Use for slots that should be populated from runtime context. |
| run_selector | [ARRunContextSelector](#ar-v1-ARRunContextSelector) |  | Required resolution policy for process, sequence, and task run context slots. |
| explicit_requirements | [resources.v1.ResourceRequirement](#resources-v1-ResourceRequirement) | repeated | Initial author-authored resource constraints. |






<a name="ar-v1-ARInputSlotDeleteMessage"></a>

### ARInputSlotDeleteMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Slot to delete. |






<a name="ar-v1-ARInputSlotMessage"></a>

### ARInputSlotMessage
ARInputSlotMessage is the authoritative config-owned input slot entity for
AR configs.

The backend is expected to derive and manage generated_property_id from the
slot identity and value kind. Users should not author or edit the generated
property directly.

Resource slots are mandatory and materialization fails if no compatible
resource binding can satisfy them. Context slots are optional and leave their
generated property empty when the requested context cannot be resolved.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable slot identifier used by configs and runtime resolution. |
| config_id | [string](#string) |  | Owning AR config. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| generated_property_id | [string](#string) |  | Server-managed property that should receive the resolved slot value at runtime. |
| resource_type | [ARResourceSlotType](#ar-v1-ARResourceSlotType) |  | Selected when this slot expects a concrete resource binding. |
| context_type | [ARContextSlotType](#ar-v1-ARContextSlotType) |  | Selected when this slot expects a runtime context value. |
| run_selector | [ARRunContextSelector](#ar-v1-ARRunContextSelector) |  | Required resolution policy for process, sequence, and task run context slots. |
| explicit_requirements | [resources.v1.ResourceRequirement](#resources-v1-ResourceRequirement) | repeated | Author-authored constraints in addition to requirements derived from consumers. |






<a name="ar-v1-ARInputSlotMessages"></a>

### ARInputSlotMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| slots | [ARInputSlotMessage](#ar-v1-ARInputSlotMessage) | repeated | Config-owned input slots. |






<a name="ar-v1-ARInputSlotUpdateMessage"></a>

### ARInputSlotUpdateMessage
ARInputSlotUpdateMessage updates the editable fields and resolution policy of
an existing slot.

The source kind and generated_property_id are intentionally not updated here.
Those are structural and should be changed via recreate. The run selector may
be updated because it changes resolution policy without changing value type.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Slot to update. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| run_selector | [ARRunContextSelector](#ar-v1-ARRunContextSelector) |  | Optional replacement policy; valid only for an existing run-context slot. The backend must load the existing slot and verify that the selector matches its immutable context_type. |
| explicit_requirements | [resources.v1.ResourceRequirements](#resources-v1-ResourceRequirements) |  | When present, replaces the explicit constraints of an existing resource slot. The backend must load the slot and enforce the same signal/asset-type compatibility rules as ARInputSlotMessage. |






<a name="ar-v1-ARRunContextSelector"></a>

### ARRunContextSelector
ARRunContextSelector selects one of an actor&#39;s runs for the owning input
slot:

- TASK_RUN_ID returns the task the selection picks.
- SEQUENCE_RUN_ID returns that task&#39;s immediate parent sequence.
- PROCESS_RUN_ID returns a process run, chosen so it stays the same while
  the actor works through it: the first ordered process run with a task the
  selection could pick (for ASSIGNED, a task assigned to the actor that isn&#39;t
  done; for ACTIONABLE, also a task the actor could take over), kept until it
  is done or aborted. LAST_COMPLETED returns the most recently completed
  process run with a task the actor completed, and NEXT_EXPECTED the process
  run after the ASSIGNED one that has a task assigned to the actor.

FIRST_IN_ERROR is intentionally limited to TASK_RUN_ID and is not projected
to a parent sequence or process.

If no run satisfies the policy, resolution produces no value and the
context slot&#39;s generated property remains empty.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| selection | [ARRunSelection](#ar-v1-ARRunSelection) |  | Policy used to choose the actor&#39;s run. |
| actor | [ARActorSelector](#ar-v1-ARActorSelector) |  | Actor whose tasks are considered. |








<a name="ar-v1-ARContextSlotType"></a>

### ARContextSlotType


| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_CONTEXT_SLOT_TYPE_UNSPECIFIED | 0 | No runtime context selected. Invalid for stored or add-requested slots. |
| AR_CONTEXT_SLOT_TYPE_LINE_ID | 1 | Slot resolves to the line containing the binding target, if known. |
| AR_CONTEXT_SLOT_TYPE_CELL_ID | 2 | Slot resolves to the targeted cell or the parent cell of the targeted station. |
| AR_CONTEXT_SLOT_TYPE_STATION_ID | 3 | Slot resolves to the targeted station. This may be empty for a cell-level binding when no station has been established by the runtime session. |
| AR_CONTEXT_SLOT_TYPE_WORKER_ID | 4 | Slot resolves to the worker authenticated in the AR application session. |
| AR_CONTEXT_SLOT_TYPE_PROCESS_RUN_ID | 5 | Slot resolves to a process run id selected by run_selector. |
| AR_CONTEXT_SLOT_TYPE_SEQUENCE_RUN_ID | 6 | Slot resolves to a sequence run id selected by run_selector. |
| AR_CONTEXT_SLOT_TYPE_TASK_RUN_ID | 7 | Slot resolves to a task run id selected by run_selector. |



<a name="ar-v1-ARResourceSlotType"></a>

### ARResourceSlotType


| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_RESOURCE_SLOT_TYPE_UNSPECIFIED | 0 | No resource kind selected. Invalid for stored or add-requested slots. |
| AR_RESOURCE_SLOT_TYPE_ROBOT | 1 | Slot expects a concrete robot instance. |
| AR_RESOURCE_SLOT_TYPE_ASSET | 2 | Slot expects a concrete asset instance. |



<a name="ar-v1-ARRunSelection"></a>

### ARRunSelection
ARRunSelection defines which of an actor&#39;s tasks a run context slot follows.

Candidate tasks are limited to ProcessRuns associated with the station or
cell targeted by the resolved ARConfigBindingMessage. The backend assigns
tasks to actors when a run is loaded and when actors become available, so
most tasks are assigned to someone; an actor is a candidate for the tasks it
could take over (TaskRun.candidate_actors). Tasks that cannot be assigned to
or performed by the selected actor are excluded unless a policy explicitly
selects historical or errored work.

Unless a policy specifies otherwise, candidate ProcessRuns are ordered by:
1. state precedence: IN_PROGRESS, READY, QUEUED
2. initiated_at ascending
3. id ascending

Within each ProcessRun, task order follows ProcessRun.task_run_ids. The
runtime must populate that list in canonical execution order. IDs provide a
deterministic tie-breaker when a policy otherwise considers candidates
equivalent.

To summarize
• ASSIGNED: the actor&#39;s own task, the one it&#39;s working on or can start now.
• ACTIONABLE: like ASSIGNED, or else work the actor could take over now.
• NEXT_EXPECTED: the actor&#39;s task after that, which may still be blocked.
• LAST_COMPLETED: the actor&#39;s most recently completed task.
• FIRST_IN_ERROR: the actor&#39;s failed task, which needs attention.

Guidance for a worker usually follows ACTIONABLE, and guidance for a robot
ASSIGNED; a robot actor can&#39;t use ACTIONABLE. Feedback that shows a task
assigned to another actor should make that clear.

| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_RUN_SELECTION_UNSPECIFIED | 0 | No selection policy specified. Invalid for a stored run selector. |
| AR_RUN_SELECTION_ACTIONABLE | 1 | Select what the actor can do now: the ASSIGNED task, or, when the actor has none, the first ordered READY task assigned to another actor or to none that the actor could take over (it is a feasible candidate, and the task can be reassigned).

Not valid for a robot actor, whose work is decided by assignment. |
| AR_RUN_SELECTION_ASSIGNED | 2 | Select the actor&#39;s own task: the first ordered task assigned to the actor that it is working on (IN_PROGRESS or SUSPENDED), or else the first ordered task assigned to it that it can start now (READY and can_do).

The task stays selected while the actor works on it, and the actor&#39;s next task is selected once it is done. Tasks assigned to other actors are never selected. |
| AR_RUN_SELECTION_NEXT_EXPECTED | 3 | Select the actor&#39;s next task after the ASSIGNED one: the first later ordered task assigned to the actor that isn&#39;t done, even if it can&#39;t start yet. Without an ASSIGNED task, the actor&#39;s first task that isn&#39;t done. |
| AR_RUN_SELECTION_LAST_COMPLETED | 4 | Select the actor&#39;s completed task with the latest completed_at timestamp. Canonical execution order and then id are used as tie-breakers. |
| AR_RUN_SELECTION_FIRST_IN_ERROR | 5 | Select the first ordered FAILED task associated with the actor (assigned to it, or with the actor as a candidate). This policy is valid only for TASK_RUN_ID. |










<a name="ar_v1_generation-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/generation.proto



<a name="ar-v1-ContextInput"></a>

### ContextInput
A property of a feedback or action definition that takes a context of the AR config, e.g. a task run ID.
Generated content mirrors it from the config&#39;s first input slot of that context type
(ARInputSlotMessage.generated_property_id); without such a slot it stays at its default. An author may wire it the
same way, or to anything else.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| property_key | [string](#string) |  | The key of a STRING property template of the definition. |
| context | [ARContextSlotType](#ar-v1-ARContextSlotType) |  |  |








<a name="ar-v1-DefinitionGeneration"></a>

### DefinitionGeneration
DefinitionGeneration says whether an instance of a feedback or action definition can be generated: created without
an author, as the default implementation of a presentation strategy role (PresentationRole) (cobotar/protocol#8).

Generated content gets only what the backend can derive from the AR config:
 - each of its context inputs (ContextInput) mirrors the config&#39;s first input slot of that context type;
 - a definition that takes a robot (a ROBOT property with the key &#34;robot&#34;) is linked to the config&#39;s robot slot;
 - a definition that needs a frame (ExecutionContract.require_frame) is anchored to `&lt;environment&gt;`, the station or
   cell the config is bound to, at a position the definition chooses so that generated panels don&#39;t overlap; a
   panel faces the user and can be moved and pinned (its &#34;face_user&#34; and &#34;moveable&#34; properties);
 - every other property keeps its default.

A role whose default is AUTHOR_ONLY is refused, and so is generated content that the config can&#39;t wire: a robot
definition in a config without exactly one robot slot.

| Name | Number | Description |
| ---- | ------ | ----------- |
| DEFINITION_GENERATION_UNSPECIFIED | 0 |  |
| DEFINITION_GENERATION_AUTO | 1 | Generated content works from its context alone, e.g. Instruction, Target ghost or Complete task. |
| DEFINITION_GENERATION_AUTO_WITH_TASK_DATA | 2 | Generated content works, but shows something only when its task carries the data it needs, and nothing for other tasks. E.g. snap guides from the task&#39;s insertion or approach offset (which recipe generation takes from the assembly node&#39;s hints in the CAD export), a tolerance zone or pose validator from its orientation constraint, or a torque confirmation from its tool-feedback validation and the part&#39;s default torque. |
| DEFINITION_GENERATION_AUTHOR_ONLY | 3 | Needs an author: content of its own (a text, an icon, a place, a zone), a resource the context doesn&#39;t give (a camera, a robot signal), or data no export carries (contact surfaces). It can&#39;t be a role&#39;s default. |










<a name="common_v1_catalog_status-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/catalog_status.proto





<a name="common-v1-CatalogStatus"></a>

### CatalogStatus
How far a built-in, system-owned catalog entry can be relied on: an AR
content definition (action, feedback, function) or an adapter definition
(robot, asset) (cobotar/protocol#40).

Every entry that isn&#39;t ACTIVE names the issue that keeps it from active in
its status_issue, e.g. &#34;cobotar/HoloCobotAR#25&#34;, so a client can show why.

| Name | Number | Description |
| ---- | ------ | ----------- |
| CATALOG_STATUS_UNSPECIFIED | 0 |  |
| CATALOG_STATUS_ACTIVE | 1 | Known to work end to end. Offered normally. |
| CATALOG_STATUS_EXPERIMENTAL | 2 | Available for new instances and supported at runtime, but not known to work yet, e.g. for experiments. Clients offer it only on request and mark it as experimental. |
| CATALOG_STATUS_DEPRECATED | 3 | Kept for existing instances, but not offered for new ones. |
| CATALOG_STATUS_DISABLED | 4 | Not available for new instances or at runtime. |










<a name="common_v1_color-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/color.proto



<a name="common-v1-Color"></a>

### Color
Represents a color. Where (255, 255, 255, 255) is solid white, (255, 0, 0, 128) is half transparent red, and so on.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| red | [uint32](#uint32) |  | Ranging from [0:255] |
| green | [uint32](#uint32) |  | Ranging from [0:255] |
| blue | [uint32](#uint32) |  | Ranging from [0:255] |
| alpha | [uint32](#uint32) |  | Ranging from [0:255] --&gt; [transparent : opaque] |















<a name="geometry_v1_anchor-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/anchor.proto



<a name="geometry-v1-Anchor"></a>

### Anchor
An anchor names a frame: a reference (the thing) and a frame of it.
References in angle brackets are reserved tokens: `&lt;environment&gt;` is the
station or cell a runtime entity belongs to, and in a process recipe
`&lt;process&gt;` and `&lt;parent&gt;` are process-local frames (cobotar/protocol#50, see
process.v1.SequenceDefinition.local_target).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| reference | [string](#string) |  | Reference point towards an object or a thing, e.g. the environment, a robot, the user, ... |
| frame | [string](#string) |  | Frame is something in relation to the reference, e.g. wrist, tcp, left-hand, ... |















<a name="geometry_v1_point-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/point.proto



<a name="geometry-v1-Point"></a>

### Point



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| x | [float](#float) |  |  |
| y | [float](#float) |  |  |
| z | [float](#float) |  |  |















<a name="geometry_v1_quad-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/quad.proto



<a name="geometry-v1-Quad"></a>

### Quad



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| x | [float](#float) |  |  |
| y | [float](#float) |  |  |
| z | [float](#float) |  |  |
| w | [float](#float) |  |  |















<a name="geometry_v1_pose-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/pose.proto



<a name="geometry-v1-LocalizedPose"></a>

### LocalizedPose
A localized pose with reference to an anchorId. The state and last updated time of the pose can be specified.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| position | [Point](#geometry-v1-Point) |  |  |
| orientation | [Quad](#geometry-v1-Quad) |  |  |
| anchor | [Anchor](#geometry-v1-Anchor) |  |  |
| state | [LocalizedState](#geometry-v1-LocalizedState) |  |  |
| last_updated | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |






<a name="geometry-v1-Pose"></a>

### Pose
A simple pose consisting of a position and orientation


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| position | [Point](#geometry-v1-Point) |  |  |
| orientation | [Quad](#geometry-v1-Quad) |  |  |








<a name="geometry-v1-LocalizedState"></a>

### LocalizedState


| Name | Number | Description |
| ---- | ------ | ----------- |
| LOCALIZED_STATE_UNSPECIFIED | 0 |  |
| LOCALIZED_STATE_FOUND | 1 |  |
| LOCALIZED_STATE_LOST | 2 |  |
| LOCALIZED_STATE_STATIC | 3 |  |










<a name="geometry_v1_vector3-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/vector3.proto



<a name="geometry-v1-Vector3"></a>

### Vector3



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| x | [float](#float) |  |  |
| y | [float](#float) |  |  |
| z | [float](#float) |  |  |















<a name="common_v1_property-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/property.proto



<a name="common-v1-AnchorExtras"></a>

### AnchorExtras



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| only_markers | [bool](#bool) |  |  |






<a name="common-v1-ColorExtras"></a>

### ColorExtras



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| step | [double](#double) |  |  |
| default | [Color](#common-v1-Color) |  | TODO: allow user-preference override |






<a name="common-v1-CreatePropertyMessage"></a>

### CreatePropertyMessage
Creates a PropertyDefinition and its required template PropertyInstance.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| parent_id | [string](#string) |  | Ownership |
| authoring_context_id | [string](#string) |  |  |
| name | [string](#string) |  | Definition

TODO [(buf.validate.field).string.(validation.v1.name_component) = true]; |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [PropertyType](#common-v1-PropertyType) |  |  |
| scope | [PropertyScope](#common-v1-PropertyScope) |  |  |
| minimum_required_permission | [PropertyPermission](#common-v1-PropertyPermission) |  |  |
| allowed_origins | [PropertyOrigin](#common-v1-PropertyOrigin) | repeated |  |
| group | [PropertyGroup](#common-v1-PropertyGroup) |  |  |
| ordering | [int32](#int32) |  |  |
| hide_group | [bool](#bool) |  |  |
| advanced | [bool](#bool) |  |  |
| allow_to_be_mirrored | [bool](#bool) |  |  |
| semantic_role | [PropertySemanticRole](#common-v1-PropertySemanticRole) |  |  |
| key | [string](#string) |  | Stable machine-readable key copied to PropertyDefinition. |
| origin | [PropertyOrigin](#common-v1-PropertyOrigin) |  | Template instance |
| scope_id | [string](#string) |  | Defaults to parent_id when empty. Needed for input-slot scopes. |
| mirror_property_definition_id | [string](#string) |  |  |
| initial_value | [PropertyValue](#common-v1-PropertyValue) |  |  |
| number_extras | [NumberExtras](#common-v1-NumberExtras) |  |  |
| enum_extras | [EnumExtras](#common-v1-EnumExtras) |  |  |
| vector3_extras | [Vector3Extras](#common-v1-Vector3Extras) |  |  |
| color_extras | [ColorExtras](#common-v1-ColorExtras) |  |  |
| pose_extras | [PoseExtras](#common-v1-PoseExtras) |  |  |
| anchor_extras | [AnchorExtras](#common-v1-AnchorExtras) |  |  |






<a name="common-v1-EnumExtras"></a>

### EnumExtras



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| placeholder | [string](#string) |  | Placeholder value shown in UI when no enum is selected |
| filter | [bool](#bool) |  | Show filter input |
| grouped | [bool](#bool) |  | If options should be grouped |
| show_icons | [bool](#bool) |  | If options have icons and these should be shown |
| max_selected_labels | [uint32](#uint32) |  | Only relevant for MultiSelect: limits number of selected labels |
| options | [EnumOption](#common-v1-EnumOption) | repeated |  |






<a name="common-v1-EnumOption"></a>

### EnumOption



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| value | [string](#string) |  |  |
| label | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| group | [string](#string) |  |  |
| disabled | [bool](#bool) |  |  |






<a name="common-v1-NumberExtras"></a>

### NumberExtras



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| min | [double](#double) | optional |  |
| max | [double](#double) | optional |  |
| step | [double](#double) | optional |  |
| unit | [string](#string) |  | &#34;mm&#34;, &#34;deg&#34;, &#34;N&#34; |
| precision | [uint32](#uint32) |  | Decimal places for display |






<a name="common-v1-PoseExtras"></a>

### PoseExtras



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| anchor_editable | [bool](#bool) |  |  |
| pose_editable | [bool](#bool) |  |  |






<a name="common-v1-PropertyDefinition"></a>

### PropertyDefinition
PropertyDefinition
  metadata/schema

Every PropertyDefinition must have exactly one template PropertyInstance stored.

Overall, we have these categories of properties:
  Static authored input
   - scope: ENTITY
   - origin: FIXED
   - example: MessageFeedback.title

 Injected runtime input
   - scope: RUNTIME
   - origin: FIXED
   - value supplied/overridden from ARResourceBinding during materialization
   - example: robot slot, asset slot

 Dynamic runtime input
   - scope: RUNTIME
   - origin: MIRROR
   - mirror_property_definition_id points to another runtime property definition
   - example: Action.active mirrors MessageFeedback.outputGaze

 Runtime output
   - scope: RUNTIME
   - origin: FIXED
   - runtime system mutates value
   - example: MessageFeedback.outputGaze


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| key | [string](#string) |  | Stable machine-readable key; unlike name, this is safe for runtime binding and capability references. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [PropertyType](#common-v1-PropertyType) |  |  |
| parent_id | [string](#string) |  | direct owner: feedback id, action id, ar_config id, etc. |
| authoring_context_id | [string](#string) |  | grouping/root context: ar_config id |
| scope | [PropertyScope](#common-v1-PropertyScope) |  |  |
| minimum_required_permission | [PropertyPermission](#common-v1-PropertyPermission) |  | UI/authoring metadata |
| allowed_origins | [PropertyOrigin](#common-v1-PropertyOrigin) | repeated |  |
| group | [PropertyGroup](#common-v1-PropertyGroup) |  |  |
| ordering | [int32](#int32) |  |  |
| hide_group | [bool](#bool) |  |  |
| advanced | [bool](#bool) |  |  |
| allow_to_be_mirrored | [bool](#bool) |  |  |
| semantic_role | [PropertySemanticRole](#common-v1-PropertySemanticRole) |  |  |
| number_extras | [NumberExtras](#common-v1-NumberExtras) |  |  |
| enum_extras | [EnumExtras](#common-v1-EnumExtras) |  |  |
| vector3_extras | [Vector3Extras](#common-v1-Vector3Extras) |  |  |
| color_extras | [ColorExtras](#common-v1-ColorExtras) |  |  |
| pose_extras | [PoseExtras](#common-v1-PoseExtras) |  |  |
| anchor_extras | [AnchorExtras](#common-v1-AnchorExtras) |  |  |






<a name="common-v1-PropertyDefinitions"></a>

### PropertyDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [PropertyDefinition](#common-v1-PropertyDefinition) | repeated |  |






<a name="common-v1-PropertyInstance"></a>

### PropertyInstance
PropertyInstance
  value/resolution in a scope

Some notes:
Authoring edits PropertyInstances whose scope_id belongs to the template/config/binding.
Runtime creates PropertyInstances whose scope_id belongs to the materialized runtime context.
Mirrors always point to PropertyDefinitions and are resolved inside the active context.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| property_definition_id | [string](#string) |  |  |
| scope | [PropertyScope](#common-v1-PropertyScope) |  | Copied value from PropertyDefinition |
| scope_id | [string](#string) |  | For ENTITY, identifies the owning template/entity scope. For RUNTIME, identifies the materialized runtime context. Template runtime instances can use the owning template/entity id. |
| origin | [PropertyOrigin](#common-v1-PropertyOrigin) |  |  |
| mirror_property_definition_id | [string](#string) |  |  |
| value | [PropertyValue](#common-v1-PropertyValue) |  |  |






<a name="common-v1-PropertyInstanceUpdate"></a>

### PropertyInstanceUpdate
PropertyInstanceUpdate
  mutate one concrete instance


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| property_instance_id | [string](#string) |  |  |
| origin | [PropertyOrigin](#common-v1-PropertyOrigin) |  |  |
| mirror_property_definition_id | [string](#string) |  |  |
| value | [PropertyValue](#common-v1-PropertyValue) |  |  |






<a name="common-v1-PropertyInstances"></a>

### PropertyInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [PropertyInstance](#common-v1-PropertyInstance) | repeated |  |






<a name="common-v1-PropertyTemplate"></a>

### PropertyTemplate
PropertyTemplate describes a property contract independently of a concrete
owning entity and authoring/runtime context. Definition catalogs expose these
templates so clients can build typed editors before an instance exists.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [PropertyType](#common-v1-PropertyType) |  |  |
| scope | [PropertyScope](#common-v1-PropertyScope) |  |  |
| minimum_required_permission | [PropertyPermission](#common-v1-PropertyPermission) |  |  |
| allowed_origins | [PropertyOrigin](#common-v1-PropertyOrigin) | repeated |  |
| group | [PropertyGroup](#common-v1-PropertyGroup) |  |  |
| ordering | [int32](#int32) |  |  |
| hide_group | [bool](#bool) |  |  |
| advanced | [bool](#bool) |  |  |
| allow_to_be_mirrored | [bool](#bool) |  |  |
| semantic_role | [PropertySemanticRole](#common-v1-PropertySemanticRole) |  |  |
| default_value | [PropertyValue](#common-v1-PropertyValue) |  | Default values are omitted when they can only be resolved in a concrete authoring/runtime context. |
| presentation_configurable | [bool](#bool) |  | True when PresentationStrategy presets may override this property. |
| number_extras | [NumberExtras](#common-v1-NumberExtras) |  |  |
| enum_extras | [EnumExtras](#common-v1-EnumExtras) |  |  |
| vector3_extras | [Vector3Extras](#common-v1-Vector3Extras) |  |  |
| color_extras | [ColorExtras](#common-v1-ColorExtras) |  |  |
| pose_extras | [PoseExtras](#common-v1-PoseExtras) |  |  |
| anchor_extras | [AnchorExtras](#common-v1-AnchorExtras) |  |  |






<a name="common-v1-PropertyValue"></a>

### PropertyValue
PropertyValue
  typed payload


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [PropertyType](#common-v1-PropertyType) |  |  |
| bool_value | [bool](#bool) | optional |  |
| int_value | [sint64](#sint64) | optional |  |
| float_value | [float](#float) | optional |  |
| double_value | [double](#double) | optional |  |
| string_value | [string](#string) | optional |  |
| vector3_value | [geometry.v1.Vector3](#geometry-v1-Vector3) |  |  |
| pose_value | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  |  |
| anchor_value | [geometry.v1.Anchor](#geometry-v1-Anchor) |  |  |
| color_value | [Color](#common-v1-Color) |  |  |
| robot_id_value | [string](#string) | optional |  |
| enum_value | [string](#string) | optional |  |
| enum_multi_value | [string](#string) | repeated |  |
| icon_value | [string](#string) | optional |  |
| asset_id_value | [string](#string) | optional |  |
| worker_id_value | [string](#string) | optional |  |






<a name="common-v1-Vector3Extras"></a>

### Vector3Extras



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| min | [double](#double) | optional |  |
| max | [double](#double) | optional |  |
| step | [double](#double) | optional |  |
| label_x | [string](#string) |  |  |
| label_y | [string](#string) |  |  |
| label_z | [string](#string) |  |  |
| unit | [string](#string) |  |  |








<a name="common-v1-PropertyGroup"></a>

### PropertyGroup


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_GROUP_UNSPECIFIED | 0 |  |
| PROPERTY_GROUP_OUTPUT | 1 |  |
| PROPERTY_GROUP_NON_EDITABLE | 2 |  |
| PROPERTY_GROUP_STYLING | 3 |  |
| PROPERTY_GROUP_LOCATION | 4 |  |
| PROPERTY_GROUP_ICON | 5 |  |
| PROPERTY_GROUP_CONFIGURATION | 6 |  |
| PROPERTY_GROUP_HIDDEN | 7 |  |
| PROPERTY_GROUP_INPUT_SLOT | 8 |  |
| PROPERTY_GROUP_ANIMATION | 9 |  |
| PROPERTY_GROUP_TARGET_INDICATOR | 10 |  |



<a name="common-v1-PropertyOrigin"></a>

### PropertyOrigin
Specifies where the value of a property originates from.

| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_ORIGIN_UNSPECIFIED | 0 |  |
| PROPERTY_ORIGIN_FIXED | 1 | Value is stored directly on the PropertyInstance. For RUNTIME properties, the template value may be overridden during materialization. Hence, in general: the value of the property is fixed and must be changed manually |
| PROPERTY_ORIGIN_MIRROR | 2 | Value is resolved by mirroring another property definition in the same runtime context. |



<a name="common-v1-PropertyPermission"></a>

### PropertyPermission


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_PERMISSION_UNSPECIFIED | 0 | Unspecified: can be edited by all |
| PROPERTY_PERMISSION_BASIC | 10 | Basic: can be edited by users with some permission to edit |
| PROPERTY_PERMISSION_COSMETIC | 20 | Cosmetic: can be edited by users with cosmetic&#43;full permission |
| PROPERTY_PERMISSION_FULL | 30 | Full: can be edited by users with full permission |
| PROPERTY_PERMISSION_NONE | 40 | None: can&#39;t be edited (e.g. outputs or stuff that requires a delete &#43; create new) |



<a name="common-v1-PropertyScope"></a>

### PropertyScope
PropertyScope

For authoring:
  ENTITY scope:
   UI edits the entity/template PropertyInstance

  RUNTIME scope:
    UI can show the definition and maybe a default initial value,
    but runtime creates ephemeral instances per materialization

| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_SCOPE_UNSPECIFIED | 0 |  |
| PROPERTY_SCOPE_ENTITY | 1 | One authored instance shared by all materializations of the owning entity. Example: MessageFeedback.title. |
| PROPERTY_SCOPE_RUNTIME | 2 | One instance per materialized runtime context. Used for runtime outputs, injected inputs, and dynamic mirrored inputs. Examples: outputGaze, robot slot, Action.active. |



<a name="common-v1-PropertySemanticRole"></a>

### PropertySemanticRole


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_SEMANTIC_ROLE_UNSPECIFIED | 0 |  |
| PROPERTY_SEMANTIC_ROLE_PANEL_BACKGROUND_COLOR | 1 | Layout / panels |
| PROPERTY_SEMANTIC_ROLE_PANEL_TEXT_COLOR | 2 |  |
| PROPERTY_SEMANTIC_ROLE_PANEL_BORDER_COLOR | 3 |  |
| PROPERTY_SEMANTIC_ROLE_PANEL_OPACITY | 4 |  |
| PROPERTY_SEMANTIC_ROLE_PANEL_CORNER_RADIUS | 5 |  |
| PROPERTY_SEMANTIC_ROLE_PRIMARY_TEXT_COLOR | 20 | Typography |
| PROPERTY_SEMANTIC_ROLE_SECONDARY_TEXT_COLOR | 21 |  |
| PROPERTY_SEMANTIC_ROLE_TEXT_SIZE | 22 |  |
| PROPERTY_SEMANTIC_ROLE_TITLE_TEXT_SIZE | 23 |  |
| PROPERTY_SEMANTIC_ROLE_ACCENT_COLOR | 40 | General state colors |
| PROPERTY_SEMANTIC_ROLE_SUCCESS_COLOR | 41 |  |
| PROPERTY_SEMANTIC_ROLE_WARNING_COLOR | 42 |  |
| PROPERTY_SEMANTIC_ROLE_ERROR_COLOR | 43 |  |
| PROPERTY_SEMANTIC_ROLE_DISABLED_COLOR | 44 |  |
| PROPERTY_SEMANTIC_ROLE_CURRENT_TASK_COLOR | 60 | Task state |
| PROPERTY_SEMANTIC_ROLE_UPCOMING_TASK_COLOR | 61 |  |
| PROPERTY_SEMANTIC_ROLE_COMPLETED_TASK_COLOR | 62 |  |
| PROPERTY_SEMANTIC_ROLE_BLOCKED_TASK_COLOR | 63 |  |
| PROPERTY_SEMANTIC_ROLE_OPTIONAL_TASK_COLOR | 64 |  |
| PROPERTY_SEMANTIC_ROLE_OPERATOR_COLOR | 80 | Actors |
| PROPERTY_SEMANTIC_ROLE_ROBOT_COLOR | 81 |  |
| PROPERTY_SEMANTIC_ROLE_SHARED_TASK_COLOR | 82 |  |
| PROPERTY_SEMANTIC_ROLE_SUPERVISOR_COLOR | 83 |  |
| PROPERTY_SEMANTIC_ROLE_PART_COLOR | 100 | Resources |
| PROPERTY_SEMANTIC_ROLE_TOOL_COLOR | 101 |  |
| PROPERTY_SEMANTIC_ROLE_ASSET_COLOR | 102 |  |
| PROPERTY_SEMANTIC_ROLE_CONTAINER_COLOR | 103 |  |
| PROPERTY_SEMANTIC_ROLE_TARGET_GHOST_COLOR | 120 | Spatial AR visuals |
| PROPERTY_SEMANTIC_ROLE_TARGET_HIGHLIGHT_COLOR | 121 |  |
| PROPERTY_SEMANTIC_ROLE_PATH_COLOR | 122 |  |
| PROPERTY_SEMANTIC_ROLE_ZONE_COLOR | 123 |  |
| PROPERTY_SEMANTIC_ROLE_ANCHOR_COLOR | 124 |  |
| PROPERTY_SEMANTIC_ROLE_ROBOT_PATH_COLOR | 140 | Robot intent |
| PROPERTY_SEMANTIC_ROLE_ROBOT_SILHOUETTE_COLOR | 141 |  |
| PROPERTY_SEMANTIC_ROLE_ROBOT_INTENT_COLOR | 142 |  |
| PROPERTY_SEMANTIC_ROLE_ROBOT_OCCUPANCY_COLOR | 143 |  |
| PROPERTY_SEMANTIC_ROLE_SUCCESS_SOUND | 160 | Audio / haptics / notification defaults |
| PROPERTY_SEMANTIC_ROLE_WARNING_SOUND | 161 |  |
| PROPERTY_SEMANTIC_ROLE_ERROR_SOUND | 162 |  |
| PROPERTY_SEMANTIC_ROLE_NOTIFICATION_ICON | 163 |  |
| PROPERTY_SEMANTIC_ROLE_PULSE_DURATION | 180 | Timing / animation |
| PROPERTY_SEMANTIC_ROLE_FADE_DURATION | 181 |  |
| PROPERTY_SEMANTIC_ROLE_ANIMATION_SPEED | 182 |  |
| PROPERTY_SEMANTIC_ROLE_HIGHLIGHT_THICKNESS | 183 |  |



<a name="common-v1-PropertyType"></a>

### PropertyType
Used to specify the type of a property

| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_TYPE_UNSPECIFIED | 0 |  |
| PROPERTY_TYPE_BOOL | 1 | Bool type property (true/false) |
| PROPERTY_TYPE_INT | 2 | Int type property |
| PROPERTY_TYPE_FLOAT | 3 | Float type property |
| PROPERTY_TYPE_DOUBLE | 4 | Double type property |
| PROPERTY_TYPE_STRING | 5 | String type property |
| PROPERTY_TYPE_VECTOR3 | 6 | Vector3 type property - {x, y, z} |
| PROPERTY_TYPE_POSE | 7 | Pose type property - LocalizedPose(id, anchor, position, orientation, state, ...) |
| PROPERTY_TYPE_ANCHOR | 8 | Anchor type property - Anchor(reference, frame) |
| PROPERTY_TYPE_COLOR | 9 | Color type property - Color(r,g,b,a) |
| PROPERTY_TYPE_ROBOT | 10 | Robot type property - robot_id as string |
| PROPERTY_TYPE_ENUM | 11 | Enum type property - string from list of strings (defined in EnumExtras) |
| PROPERTY_TYPE_ENUM_MULTI | 12 | Enum-multi type property - select multiple strings from list of strings (defined in EnumExtras) |
| PROPERTY_TYPE_ICON | 13 | Icon property type - icon-name-something from https://pictogrammers.com/ |
| PROPERTY_TYPE_ASSET | 14 | Asset type property - asset_id as string |
| PROPERTY_TYPE_WORKER | 15 | Worker type property - worker_id as string |










<a name="ar_v1_action_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/action_definition.proto



<a name="ar-v1-ActionDefinition"></a>

### ActionDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identity of this immutable built-in definition revision. |
| key | [string](#string) |  | Stable logical identity shared by every revision of this definition. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [ActionType](#ar-v1-ActionType) |  |  |
| group | [ActionGroup](#ar-v1-ActionGroup) |  |  |
| revision | [uint64](#uint64) |  | Monotonic revision of the externally visible definition contract. |
| status | [common.v1.CatalogStatus](#common-v1-CatalogStatus) |  | How far the definition can be relied on (cobotar/protocol#40). |
| status_issue | [string](#string) |  | The issue that keeps the definition from ACTIVE, e.g. &#34;cobotar/HoloCobotAR#25&#34;: required unless the status is ACTIVE. |
| properties | [common.v1.PropertyTemplate](#common-v1-PropertyTemplate) | repeated |  |
| execution | [ExecutionContract](#ar-v1-ExecutionContract) |  |  |
| resource_requirements | [resources.v1.ConsumerResourceRequirement](#resources-v1-ConsumerResourceRequirement) | repeated |  |
| generation | [DefinitionGeneration](#ar-v1-DefinitionGeneration) |  | Whether an instance can be generated, as a presentation strategy role&#39;s default (cobotar/protocol#8). |
| context_inputs | [ContextInput](#ar-v1-ContextInput) | repeated | The properties that take a context of the AR config, e.g. a task run ID, which generated content mirrors from the config&#39;s input slots. |






<a name="ar-v1-ActionDefinitions"></a>

### ActionDefinitions
The catalog service additionally enforces that revisions sharing a key also
share a type, and that at most one revision per key/type is ACTIVE or
EXPERIMENTAL.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ActionDefinition](#ar-v1-ActionDefinition) | repeated |  |








<a name="ar-v1-ActionGroup"></a>

### ActionGroup


| Name | Number | Description |
| ---- | ------ | ----------- |
| ACTION_GROUP_UNSPECIFIED | 0 |  |
| ACTION_GROUP_GENERAL | 1 |  |
| ACTION_GROUP_ROBOT | 2 |  |
| ACTION_GROUP_TASK | 3 |  |










<a name="ar_v1_ar_config_binding-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/ar_config_binding.proto



<a name="ar-v1-ARConfigBindingMessage"></a>

### ARConfigBindingMessage
ARConfigBindingMessage binds a reusable ARConfig to a concrete runtime
workspace.

Runtime resolution should typically work like this:
- load bindings targeted directly at the active station
- load bindings targeted at the parent cell
- sort by standalone/priority
- apply property_overrides after the config template is loaded
- populate resource slot properties and runtime context values afterwards

This keeps ARConfig authoring reusable while making station/cell-specific
resource wiring explicit and safe.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable binding identifier. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| station_id | [string](#string) |  | Station this binding targets directly. |
| cell_id | [string](#string) |  | Cell this binding targets directly. |
| ar_config_id | [string](#string) |  | Reusable AR config template to bind. |
| disabled | [bool](#bool) |  | If true, the binding should be ignored by resolution. |
| standalone | [bool](#bool) |  | If true, only standalone bindings with the highest priority should be shown. |
| priority | [int32](#int32) |  | Higher values should be resolved before lower values. |
| resource_bindings | [ARResourceBinding](#ar-v1-ARResourceBinding) | repeated | Concrete resource assignments for config-declared slots. |
| property_overrides | [common.v1.PropertyInstanceUpdate](#common-v1-PropertyInstanceUpdate) | repeated | Station/cell-local values applied to config properties before runtime values. |






<a name="ar-v1-ARConfigBindingMessages"></a>

### ARConfigBindingMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| bindings | [ARConfigBindingMessage](#ar-v1-ARConfigBindingMessage) | repeated | Station/cell bindings for reusable AR configs. |






<a name="ar-v1-ARResourceBinding"></a>

### ARResourceBinding
ARResourceBinding binds a config-declared slot to a concrete resource
instance owned by the target station or cell.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| slot_id | [string](#string) |  | Config-declared slot to satisfy. |
| robot_instance_id | [string](#string) |  | Concrete robot instance selected for the slot. |
| asset_instance_id | [string](#string) |  | Concrete asset instance selected for the slot. |
| status | [ARResourceBindingStatus](#ar-v1-ARResourceBindingStatus) |  | Server-evaluated status; UNSPECIFIED is accepted only before evaluation. |
| unmet_requirements | [ARUnmetResourceRequirement](#ar-v1-ARUnmetResourceRequirement) | repeated | Missing capabilities grouped with every affected consumer. |






<a name="ar-v1-ARResourceRequirementConsumer"></a>

### ARResourceRequirementConsumer
ARResourceRequirementConsumer identifies the config entity affected by an
unmet requirement. An input slot is the consumer for an explicit constraint.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| input_slot_id | [string](#string) |  |  |
| feedback_id | [string](#string) |  |  |
| action_id | [string](#string) |  |  |
| function_id | [string](#string) |  |  |






<a name="ar-v1-ARUnmetResourceRequirement"></a>

### ARUnmetResourceRequirement
ARUnmetResourceRequirement reports one unmet requirement and every consumer
affected by it. Clients can group these entries by consumer to determine
which optional features must degrade. For a property-selected signal, the
reported requirement contains the resolved signal_id and keeps data_type
UNSPECIFIED to mean any data type.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| requirement | [resources.v1.ResourceRequirement](#resources-v1-ResourceRequirement) |  |  |
| consumers | [ARResourceRequirementConsumer](#ar-v1-ARResourceRequirementConsumer) | repeated |  |








<a name="ar-v1-ARResourceBindingStatus"></a>

### ARResourceBindingStatus
ARResourceBindingStatus is the result of evaluating a concrete resource
against a slot&#39;s explicit and consumer-derived requirements.

| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_RESOURCE_BINDING_STATUS_UNSPECIFIED | 0 |  |
| AR_RESOURCE_BINDING_STATUS_SATISFIED | 1 |  |
| AR_RESOURCE_BINDING_STATUS_DEGRADED | 2 |  |
| AR_RESOURCE_BINDING_STATUS_UNSATISFIED | 3 |  |
| AR_RESOURCE_BINDING_STATUS_UNVERIFIED | 4 | One or more requirements cannot be evaluated because the adapter has not reported enough capability information. |
| AR_RESOURCE_BINDING_STATUS_OFFLINE | 5 | The adapter of the bound resource isn&#39;t running, so none of the slot&#39;s requirements are available until it is back. unmet_requirements lists every requirement, required and optional, with the consumers that need it; a slot without requirements keeps its status. This is runtime state: the backend doesn&#39;t store it and reports it only for existing bindings, never for binding candidates. |










<a name="ar_v1_ar_binding_candidates-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/ar_binding_candidates.proto



<a name="ar-v1-ARBindingCandidate"></a>

### ARBindingCandidate
ARBindingCandidate describes what a new binding to one resource would look
like according to the backend&#39;s authoritative capability evaluator.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_instance_id | [string](#string) |  | Robot instance evaluated by this candidate. |
| asset_instance_id | [string](#string) |  | Asset instance evaluated by this candidate. |
| status | [ARResourceBindingStatus](#ar-v1-ARResourceBindingStatus) |  | Status a new binding to this resource would receive. |
| unmet_requirements | [ARUnmetResourceRequirement](#ar-v1-ARUnmetResourceRequirement) | repeated | Requirements the resource is known not to satisfy, grouped with affected consumers. |
| unverified_requirements | [ARResourceRequirementUsage](#ar-v1-ARResourceRequirementUsage) | repeated | Requirements the adapter has not reported enough capability information to evaluate. |
| bindable | [bool](#bool) |  | Whether creating a binding to this resource would be accepted. |






<a name="ar-v1-ARBindingCandidatesRequest"></a>

### ARBindingCandidatesRequest
ARBindingCandidatesRequest asks the backend to evaluate resources for one
resource slot without creating or changing an AR config binding.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| ar_config_id | [string](#string) |  | AR config containing the resource slot to evaluate. |
| slot_id | [string](#string) |  | Resource input slot whose requirements and candidates are evaluated. |
| robot_instance_ids | [string](#string) | repeated | Optional robot candidates. Empty means evaluate every robot when the slot expects a robot. The backend must reject this filter for an asset slot. |
| asset_instance_ids | [string](#string) | repeated | Optional asset candidates. Empty means evaluate every asset when the slot expects an asset. The backend must reject this filter for a robot slot. |






<a name="ar-v1-ARBindingCandidatesResponse"></a>

### ARBindingCandidatesResponse
ARBindingCandidatesResponse contains the resolved requirements of one
resource slot and the backend&#39;s evaluation of each candidate resource.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| requirements | [ARResourceRequirementUsage](#ar-v1-ARResourceRequirementUsage) | repeated | Requirements resolved from the slot&#39;s explicit constraints and every feedback, action, or function that consumes the slot. |
| candidates | [ARBindingCandidate](#ar-v1-ARBindingCandidate) | repeated | Candidate resources evaluated against the resolved slot requirements. |






<a name="ar-v1-ARResourceRequirementUsage"></a>

### ARResourceRequirementUsage
ARResourceRequirementUsage identifies every consumer that contributes a
resolved requirement to a slot. Explicit slot constraints name the slot as
their consumer.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| requirement | [resources.v1.ResourceRequirement](#resources-v1-ResourceRequirement) |  | Resolved requirement contributed to the slot. |
| consumers | [ARResourceRequirementConsumer](#ar-v1-ARResourceRequirementConsumer) | repeated | Feedbacks, actions, functions, or the slot constraint that contribute this requirement. |















<a name="ar_v1_presentation_binding-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/presentation_binding.proto



<a name="ar-v1-PresentationBinding"></a>

### PresentationBinding
Binds one PresentationRole from the ARConfig&#39;s active PresentationStrategy
to one concrete AR-content entity owned by the same ARConfig.

Functions are intentionally not presentation bindings. Supporting Functions
are implementation dependencies and should be reconciled by the backend.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| role_key | [string](#string) |  |  |
| feedback_id | [string](#string) |  |  |
| action_id | [string](#string) |  |  |






<a name="ar-v1-PresentationBindingReset"></a>

### PresentationBindingReset



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| config_id | [string](#string) |  |  |
| role_key | [string](#string) |  |  |






<a name="ar-v1-PresentationBindingUpdate"></a>

### PresentationBindingUpdate



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| config_id | [string](#string) |  |  |
| binding | [PresentationBinding](#ar-v1-PresentationBinding) |  |  |















<a name="ar_v1_ar_config-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/ar_config.proto



<a name="ar-v1-ARConfigAddMessage"></a>

### ARConfigAddMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| primary_type | [ARConfigPrimaryType](#ar-v1-ARConfigPrimaryType) |  | Main purpose used to seed default properties and feedback presets. |
| ar_disappear_distance | [int64](#int64) |  | Threshold distance in cm all AR elements should disappear. 0 = ignored |
| presentation_strategy_id | [string](#string) |  |  |






<a name="ar-v1-ARConfigInfoMessage"></a>

### ARConfigInfoMessage
Just delete this?


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable config identifier. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |






<a name="ar-v1-ARConfigInfoMessages"></a>

### ARConfigInfoMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| infos | [ARConfigInfoMessage](#ar-v1-ARConfigInfoMessage) | repeated | Lightweight AR config metadata entries. |






<a name="ar-v1-ARConfigMessage"></a>

### ARConfigMessage
ARConfigMessage is the reusable authoring-time template for an AR experience.

It references feedback, actions, helpers, properties, and input slots that
are later materialized through ARConfigBindingMessage and runtime resolution.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable config identifier. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| primary_type | [ARConfigPrimaryType](#ar-v1-ARConfigPrimaryType) |  | Main purpose used to seed default properties and feedback presets. |
| ar_disappear_distance | [int64](#int64) |  | Threshold distance in cm all AR elements should disappear. 0 = ignored |
| input_slots | [ARInputSlotMessage](#ar-v1-ARInputSlotMessage) | repeated | Authoritative config-owned input slots, edited directly as ARInputSlotMessage entities. |
| presentation_strategy_id | [string](#string) |  | no strategy --&gt; traditional/manual ARConfig, strategy --&gt; adaptive presentation is enabled |
| presentation_bindings | [PresentationBinding](#ar-v1-PresentationBinding) | repeated |  |






<a name="ar-v1-ARConfigMessages"></a>

### ARConfigMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ARConfigMessage](#ar-v1-ARConfigMessage) | repeated | AR config templates. |






<a name="ar-v1-ARConfigUpdateMessage"></a>

### ARConfigUpdateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable config identifier. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| ar_disappear_distance | [int64](#int64) |  | Threshold distance in cm all AR elements should disappear. 0 = ignored |
| presentation_strategy_id | [string](#string) |  |  |








<a name="ar-v1-ARConfigPrimaryType"></a>

### ARConfigPrimaryType
ARConfigPrimaryType describes the main authoring/runtime purpose of an AR configuration.

The primary type can be used by the backend or authoring UI to create the most
relevant default properties, feedback elements, and visual styling tokens for
a newly created AR configuration.

It is intentionally a high-level category rather than a complete list of all
feedback types. A configuration may still contain any combination of feedback,
actions, properties, and input slots.

| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_CONFIG_PRIMARY_TYPE_UNSPECIFIED | 0 |  |
| AR_CONFIG_PRIMARY_TYPE_GENERAL | 1 | General-purpose AR configuration with only basic defaults. |
| AR_CONFIG_PRIMARY_TYPE_ASSEMBLY_GUIDANCE | 2 | Step-by-step AR guidance for assembly tasks. Typical defaults: instruction panel, target ghost, part/tool highlights, checklist, current/completed task colors. |
| AR_CONFIG_PRIMARY_TYPE_PROCEDURE_CHECKLIST | 3 | Procedure/checklist-oriented guidance such as startup, shutdown, maintenance, cleaning, or recovery procedures. Typical defaults: checklist panel, confirmation controls, warning/success colors, compact status indicators. |
| AR_CONFIG_PRIMARY_TYPE_ROBOT_GUIDANCE | 4 | Robot-awareness configuration focused on communicating robot intent. Typical defaults: robot path color, robot silhouette color, robot status, robot warning/occupancy styling. |
| AR_CONFIG_PRIMARY_TYPE_COLLABORATION_GUIDANCE | 5 | Human-robot collaboration configuration focused on shared tasks, handovers, synchronization, and actor assignments. Typical defaults: operator color, robot color, shared task color, handover zone styling, synchronization indicators. |
| AR_CONFIG_PRIMARY_TYPE_VALIDATION_INSPECTION | 6 | Validation/inspection-oriented configuration focused on confirming whether work was completed correctly. Typical defaults: validation panel, ruler/measurement styling, vision confirmation indicators, warning/error/success colors. |
| AR_CONFIG_PRIMARY_TYPE_PROCESS_OVERVIEW | 7 | Overview/dashboard-style configuration for process status, task queues, assignments, and runtime control. Typical defaults: overview panel, progress indicators, task status colors, reassignment and completion controls. |
| AR_CONFIG_PRIMARY_TYPE_TRAINING_GUIDANCE | 8 | Training/onboarding configuration with stronger guidance, explanations, examples, and optional help content. Typical defaults: larger instruction panels, help icons, tutorial prompts, slower animations, and extra confirmation feedback. |
| AR_CONFIG_PRIMARY_TYPE_SAFETY_GUIDANCE | 9 | Safety-focused configuration used to communicate hazards, restricted zones, required approvals, or critical warnings. Typical defaults: warning/error colors, safety zones, alert sounds, approval prompts, and high-visibility icons. |










<a name="ar_v1_feedback-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/feedback.proto



<a name="ar-v1-FeedbackAddMessage"></a>

### FeedbackAddMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| config_id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| feedback_definition_id | [string](#string) |  |  |
| robot_property_id | [string](#string) |  | If required, this should point to a property definition of type ROBOT |
| anchor | [geometry.v1.Anchor](#geometry-v1-Anchor) |  |  |
| link_default_properties | [bool](#bool) |  |  |






<a name="ar-v1-FeedbackMessage"></a>

### FeedbackMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| feedback_definition_id | [string](#string) |  |  |
| config_id | [string](#string) |  |  |
| provenance | [ARContentProvenance](#ar-v1-ARContentProvenance) |  |  |






<a name="ar-v1-FeedbackMessages"></a>

### FeedbackMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| feedbacks | [FeedbackMessage](#ar-v1-FeedbackMessage) | repeated |  |






<a name="ar-v1-FeedbackUpdateMessage"></a>

### FeedbackUpdateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| participation | [AdaptiveParticipation](#ar-v1-AdaptiveParticipation) |  |  |






<a name="ar-v1-RequestFeedbackOwnership"></a>

### RequestFeedbackOwnership
Request feedback ownership.
Only possible to be called on STRATEGY/MANAGED feedback.
It will result in AUTHOR/AVAILABLE


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |








<a name="ar-v1-FeedbackType"></a>

### FeedbackType
Whether a type can be generated, created without an author as a presentation strategy role&#39;s default, is said by
its definitions&#39; `generation` (DefinitionGeneration, cobotar/protocol#8). Most process, resource, spatial and robot
feedback is AUTO: it works from the config&#39;s context (a task, sequence or process run, a robot slot). Snap guides,
tolerance zone, pose validator and torque confirmation are AUTO_WITH_TASK_DATA: they need data the task may carry
(an insertion or approach offset, an orientation constraint, tool-feedback validation and a part&#39;s torque). Message,
icon, highlight, zone, sound, ruler, vision confirmation and contact surface highlight are AUTHOR_ONLY.

| Name | Number | Description |
| ---- | ------ | ----------- |
| FEEDBACK_TYPE_UNSPECIFIED | 0 |  |
| FEEDBACK_TYPE_TARGET_GHOST | 10 | Shows a ghost/translucent preview of the final placement. |
| FEEDBACK_TYPE_TARGET_HIGHLIGHT | 11 | Highlights the precise interaction point (e.g. hole, connector) of the task run in `task_run_id`, at its target. It needs a task run: without one it shows nothing (cobotar/Authoring#9). |
| FEEDBACK_TYPE_SNAP_GUIDES | 12 | Shows insertion direction, rotation, or alignment guides. |
| FEEDBACK_TYPE_CONTACT_SURFACE_HIGHLIGHT | 13 | Highlights surfaces that should meet or align. |
| FEEDBACK_TYPE_TOLERANCE_ZONE | 14 | Shows acceptable placement zone / tolerance envelope. |
| FEEDBACK_TYPE_EXPLODED_VIEW | 15 | Shows an exploded assembly view (optionally animated) of the sequence run in `sequence_run_id`. |
| FEEDBACK_TYPE_PART_HIGHLIGHT | 30 | Highlights a part instance where it is. It&#39;s bound to the part instance in `part_instance_id`, or to the task run in `task_run_id`, which takes precedence: then it highlights the first of the task run&#39;s candidate part instances (TaskRuntimeBinding.candidate_part_instance_ids) that has a known location (cobotar/Authoring#9). |
| FEEDBACK_TYPE_TOOL_HIGHLIGHT | 31 | Highlights a tool instance where it is. It&#39;s bound to the tool instance in `tool_instance_id`, or to the task run in `task_run_id`, which takes precedence: then it highlights the first, best tool of the task run&#39;s tool provision (TaskRuntimeBinding.tool), and nothing when the actor needs no tool (cobotar/Authoring#9). |
| FEEDBACK_TYPE_CONSUMABLE_INDICATOR | 32 | Shows how much is left of a part instance, such as a reel, a bag or a box (cobotar/Authoring#117). Its subject is Part highlight&#39;s: the part instance in `part_instance_id`, or, when `task_run_id` is set, which takes precedence, the first of the task run&#39;s candidate part instances that has a known location. It&#39;s placed where that instance is, without a frame. It shows the instance&#39;s quantity (product.v1.PartInstance.quantity) and doesn&#39;t compute consumption: whoever uses material updates the instance. Amounts are in the instance&#39;s unit, which it outputs (`unit`) with `remaining_amount`; `quantity_known` is false without a subject or without a quantity, so a remaining amount of 0 then means unknown rather than empty, and `low` is true when the quantity is known and at or below `low_threshold`. |
| FEEDBACK_TYPE_INSTRUCTION | 50 | Shows the instruction of the task run in `task_run_id`. |
| FEEDBACK_TYPE_CHECKLIST | 51 | Shows the task runs of the process run in `process_run_id`: current, previous and upcoming. It selects the task run in `current_task_run_id` until the operator picks another, and publishes the selection in `selected_task_run_id`. |
| FEEDBACK_TYPE_PROGRESS_PANEL | 52 | Shows an overview of the process run in `process_run_id`. Its `progress` (0 to 1) is resolved from the run: the share of its task runs that are done (cobotar/Authoring#9). |
| FEEDBACK_TYPE_DEPENDENCY_GRAPH | 53 | Shows task dependencies or branching structure. |
| FEEDBACK_TYPE_TIME_ESTIMATE | 54 | Shows task/sequence timing estimates. |
| FEEDBACK_TYPE_RULER | 70 | Shows measurement guides (length, gap, angle, etc.). |
| FEEDBACK_TYPE_POSE_VALIDATOR | 71 | Shows pose difference compared to target. |
| FEEDBACK_TYPE_VISION_CONFIRMATION | 72 | Shows camera/system-based verification result. |
| FEEDBACK_TYPE_TORQUE_CONFIRMATION | 73 | Shows measured torque compared to expected. |
| FEEDBACK_TYPE_ROBOT_PATH | 90 | Shows the expected robot motion path. |
| FEEDBACK_TYPE_ROBOT_WAYPOINTS | 91 | Shows robot waypoints. |
| FEEDBACK_TYPE_ROBOT_SILHOUETTE | 92 | Shows a future robot pose/silhouette. |
| FEEDBACK_TYPE_ROBOT_INTENT_CONE | 93 | Shows robot intended interaction zone. |
| FEEDBACK_TYPE_ROBOT_OCCUPANCY_VOLUME | 94 | Shows robot occupied future volume. |
| FEEDBACK_TYPE_ROBOT_STATUS | 95 | Shows robot status. |
| FEEDBACK_TYPE_ROBOT_LIGHT | 96 | Physical robot light state. |
| FEEDBACK_TYPE_HANDOVER_ZONE | 120 | Shows human-robot handover zone. |
| FEEDBACK_TYPE_SYNCHRONIZATION_BARRIER | 121 | Shows synchronization barrier / waiting state. |
| FEEDBACK_TYPE_SHARED_TASK_INDICATOR | 122 | Shows task shared between actors. |
| FEEDBACK_TYPE_ROBOT_ATTENTION | 123 | Shows robot attention/focus object. |
| FEEDBACK_TYPE_MESSAGE | 200 |  |
| FEEDBACK_TYPE_ICON | 201 |  |
| FEEDBACK_TYPE_HIGHLIGHT | 202 |  |
| FEEDBACK_TYPE_ZONE | 203 |  |
| FEEDBACK_TYPE_PLAY_SOUND | 204 |  |










<a name="ar_v1_property_influence-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/property_influence.proto



<a name="ar-v1-PropertyInfluence"></a>

### PropertyInfluence



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| property_key | [string](#string) |  |  |
| axis | [AssistanceScalingAxis](#ar-v1-AssistanceScalingAxis) |  |  |
| influence | [PropertyInfluenceType](#ar-v1-PropertyInfluenceType) |  |  |








<a name="ar-v1-AssistanceScalingAxis"></a>

### AssistanceScalingAxis


| Name | Number | Description |
| ---- | ------ | ----------- |
| ASSISTANCE_SCALING_AXIS_UNSPECIFIED | 0 |  |
| ASSISTANCE_SCALING_AXIS_PRESENTATION | 1 |  |
| ASSISTANCE_SCALING_AXIS_SEMANTIC_DETAIL | 2 |  |
| ASSISTANCE_SCALING_AXIS_SCOPE | 3 |  |



<a name="ar-v1-PropertyInfluenceType"></a>

### PropertyInfluenceType


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROPERTY_INFLUENCE_TYPE_UNSPECIFIED | 0 |  |
| PROPERTY_INFLUENCE_TYPE_MODULATES | 1 | Changes strength along an axis. |
| PROPERTY_INFLUENCE_TYPE_ENABLES | 2 | Property enables/disables a capability or additional information. |
| PROPERTY_INFLUENCE_TYPE_SELECTS | 3 | Property selects between discrete representations/modes. |










<a name="ar_v1_semantic_source-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/semantic_source.proto



<a name="ar-v1-SemanticSourceRequirement"></a>

### SemanticSourceRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| source | [SemanticSourceType](#ar-v1-SemanticSourceType) |  |  |
| value_type | [SemanticValueType](#ar-v1-SemanticValueType) |  |  |
| optional | [bool](#bool) |  |  |








<a name="ar-v1-AssistanceSemantic"></a>

### AssistanceSemantic


| Name | Number | Description |
| ---- | ------ | ----------- |
| ASSISTANCE_SEMANTIC_UNSPECIFIED | 0 |  |
| ASSISTANCE_SEMANTIC_LOCATE_ENTITY | 1 |  |
| ASSISTANCE_SEMANTIC_DIRECT_ATTENTION | 2 |  |
| ASSISTANCE_SEMANTIC_SHOW_TARGET_POSITION | 10 |  |
| ASSISTANCE_SEMANTIC_SHOW_TARGET_ORIENTATION | 11 |  |
| ASSISTANCE_SEMANTIC_SUPPORT_ALIGNMENT | 12 |  |
| ASSISTANCE_SEMANTIC_COMMUNICATE_ACTION | 20 |  |
| ASSISTANCE_SEMANTIC_COMMUNICATE_CONSTRAINT | 21 |  |
| ASSISTANCE_SEMANTIC_COMMUNICATE_EXCEPTION | 22 |  |
| ASSISTANCE_SEMANTIC_COMMUNICATE_VARIANT | 23 |  |
| ASSISTANCE_SEMANTIC_REQUEST_ACKNOWLEDGEMENT | 30 |  |
| ASSISTANCE_SEMANTIC_VERIFY_STATE | 31 |  |
| ASSISTANCE_SEMANTIC_ESTABLISH_COMPLETION | 32 |  |
| ASSISTANCE_SEMANTIC_PRESENT_ACTION | 40 |  |
| ASSISTANCE_SEMANTIC_COMMUNICATE_ACTION_CONSEQUENCE | 41 |  |
| ASSISTANCE_SEMANTIC_PROTECT_ACTION | 42 |  |



<a name="ar-v1-SemanticSourceType"></a>

### SemanticSourceType


| Name | Number | Description |
| ---- | ------ | ----------- |
| SEMANTIC_SOURCE_TYPE_UNSPECIFIED | 0 |  |
| SEMANTIC_SOURCE_TYPE_ACTION | 1 |  |
| SEMANTIC_SOURCE_TYPE_SUBJECT | 2 |  |
| SEMANTIC_SOURCE_TYPE_SUBJECT_LABEL | 3 |  |
| SEMANTIC_SOURCE_TYPE_SUBJECT_GEOMETRY | 4 |  |
| SEMANTIC_SOURCE_TYPE_CURRENT_POSE | 10 |  |
| SEMANTIC_SOURCE_TYPE_TARGET_POSE | 11 |  |
| SEMANTIC_SOURCE_TYPE_CONSTRAINT | 20 |  |
| SEMANTIC_SOURCE_TYPE_COMPLETION_CRITERION | 21 |  |
| SEMANTIC_SOURCE_TYPE_VARIANT_CONTEXT | 22 |  |
| SEMANTIC_SOURCE_TYPE_PROCESS_TRANSITION | 30 |  |



<a name="ar-v1-SemanticValueType"></a>

### SemanticValueType


| Name | Number | Description |
| ---- | ------ | ----------- |
| SEMANTIC_VALUE_TYPE_UNSPECIFIED | 0 |  |
| SEMANTIC_VALUE_TYPE_ENTITY | 1 |  |
| SEMANTIC_VALUE_TYPE_FACT | 2 |  |
| SEMANTIC_VALUE_TYPE_ACTION | 3 |  |
| SEMANTIC_VALUE_TYPE_SPATIAL_ANCHOR | 10 |  |
| SEMANTIC_VALUE_TYPE_POSE | 11 |  |
| SEMANTIC_VALUE_TYPE_GEOMETRY | 12 |  |
| SEMANTIC_VALUE_TYPE_PATH | 13 |  |
| SEMANTIC_VALUE_TYPE_REGION | 14 |  |
| SEMANTIC_VALUE_TYPE_PROCESS_TRANSITION | 20 |  |










<a name="ar_v1_feedback_capability-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/feedback_capability.proto



<a name="ar-v1-FeedbackCapability"></a>

### FeedbackCapability
Capability says what assistance it can provide.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| semantic | [AssistanceSemantic](#ar-v1-AssistanceSemantic) |  |  |
| target_types | [SemanticValueType](#ar-v1-SemanticValueType) | repeated | Empty target_types means the capability does not impose a target-type restriction. |
| source_requirements | [SemanticSourceRequirement](#ar-v1-SemanticSourceRequirement) | repeated |  |
| property_influences | [PropertyInfluence](#ar-v1-PropertyInfluence) | repeated |  |















<a name="ar_v1_feedback_features-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/feedback_features.proto



<a name="ar-v1-FeedbackFeature"></a>

### FeedbackFeature
Describes a type-level behavior supported by a feedback implementation.
Capability metadata is server-owned and intended for read-only discovery by
authoring clients. It does not describe whether a particular feedback
instance is currently active.

Feature says what behavior/configuration the implementation exposes.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  | Stable machine-readable feature identifier. |
| description | [string](#string) |  | Human-readable explanation shown by authoring tools. |
| property_keys | [string](#string) | repeated | Stable PropertyDefinition keys used to configure this feature. |















<a name="ar_v1_feedback_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/feedback_definition.proto



<a name="ar-v1-FeedbackDefinition"></a>

### FeedbackDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identity of this immutable built-in definition revision. |
| key | [string](#string) |  | Stable logical identity shared by every revision of this definition. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [FeedbackType](#ar-v1-FeedbackType) |  |  |
| group | [FeedbackGroup](#ar-v1-FeedbackGroup) |  |  |
| revision | [uint64](#uint64) |  | Monotonic revision of the externally visible definition contract. |
| status | [common.v1.CatalogStatus](#common-v1-CatalogStatus) |  | How far the definition can be relied on (cobotar/protocol#40). |
| status_issue | [string](#string) |  | The issue that keeps the definition from ACTIVE, e.g. &#34;cobotar/HoloCobotAR#25&#34;: required unless the status is ACTIVE. |
| properties | [common.v1.PropertyTemplate](#common-v1-PropertyTemplate) | repeated |  |
| features | [FeedbackFeature](#ar-v1-FeedbackFeature) | repeated | Implementation/configuration features |
| capabilities | [FeedbackCapability](#ar-v1-FeedbackCapability) | repeated | Assistance semantics |
| execution | [ExecutionContract](#ar-v1-ExecutionContract) |  |  |
| resource_requirements | [resources.v1.ConsumerResourceRequirement](#resources-v1-ConsumerResourceRequirement) | repeated |  |
| generation | [DefinitionGeneration](#ar-v1-DefinitionGeneration) |  | Whether an instance can be generated, as a presentation strategy role&#39;s default (cobotar/protocol#8). |
| context_inputs | [ContextInput](#ar-v1-ContextInput) | repeated | The properties that take a context of the AR config, e.g. a task run ID, which generated content mirrors from the config&#39;s input slots. |






<a name="ar-v1-FeedbackDefinitions"></a>

### FeedbackDefinitions
The catalog service additionally enforces that revisions sharing a key also
share a type, and that at most one revision per key/type is ACTIVE or
EXPERIMENTAL.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [FeedbackDefinition](#ar-v1-FeedbackDefinition) | repeated |  |








<a name="ar-v1-FeedbackGroup"></a>

### FeedbackGroup


| Name | Number | Description |
| ---- | ------ | ----------- |
| FEEDBACK_GROUP_UNSPECIFIED | 0 |  |
| FEEDBACK_GROUP_GENERAL | 1 | Generic UI and feedback elements not tied to a specific semantic domain. |
| FEEDBACK_GROUP_SPATIAL | 2 | Spatial guidance and task-localized visualizations. |
| FEEDBACK_GROUP_RESOURCE | 3 | Resource guidance (parts, tools, consumables, assets). |
| FEEDBACK_GROUP_PROCESS | 4 | Process flow, task lists, instructions, dependencies, and status. |
| FEEDBACK_GROUP_VALIDATION | 5 | Validation and verification guidance. |
| FEEDBACK_GROUP_ROBOT | 6 | Robot awareness and robot intent visualizations. |
| FEEDBACK_GROUP_COLLABORATION | 7 | Human-robot collaboration semantics. |










<a name="ar_v1_function-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/function.proto



<a name="ar-v1-FunctionAddMessage"></a>

### FunctionAddMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| config_id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| function_definition_id | [string](#string) |  |  |
| robot_property_id | [string](#string) |  | If the function uses a robot, this should point to a property definition of type ROBOT, e.g. a robot input slot&#39;s property, which the function&#39;s robot property then mirrors |






<a name="ar-v1-FunctionMessage"></a>

### FunctionMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| function_definition_id | [string](#string) |  |  |
| config_id | [string](#string) |  |  |
| provenance | [ARContentProvenance](#ar-v1-ARContentProvenance) |  |  |






<a name="ar-v1-FunctionMessages"></a>

### FunctionMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [FunctionMessage](#ar-v1-FunctionMessage) | repeated |  |






<a name="ar-v1-FunctionUpdateMessage"></a>

### FunctionUpdateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |








<a name="ar-v1-FunctionType"></a>

### FunctionType


| Name | Number | Description |
| ---- | ------ | ----------- |
| FUNCTION_TYPE_UNSPECIFIED | 0 |  |
| FUNCTION_TYPE_PROXIMITY | 10 | Evaluates whether two spatial entities are within a configured distance. |
| FUNCTION_TYPE_STATIONARY | 11 | Evaluates whether a spatial entity is stationary. |
| FUNCTION_TYPE_TIMER | 21 | Produces an active output for a configured duration after being triggered. A rising edge of `trigger` makes `active` true for `duration`; a new rising edge while it&#39;s active restarts the duration. |
| FUNCTION_TYPE_DELAY | 22 | Propagates a boolean input after a configured delay: a transport delay. Every transition of `input`, rising and falling, reaches `output` `delay` after it happened, so `output` is `input` as it was `delay` ago, and a pulse shorter than the delay is kept rather than swallowed (Debounce filters short pulses). A changed `delay` re-times the waiting transitions too: each is due when it happened plus the new delay, and those already past that arrive at once. Due times follow the order the transitions happened in, so they arrive in that order. `pending` is true while a transition is waiting to reach `output`. |
| FUNCTION_TYPE_TIMEOUT | 23 | Indicates that an expected event did not occur within a configured duration. A rising edge of `trigger` starts a window of `duration`, or restarts a running one, and clears `timed_out`. The window is satisfied, and ends, when `expected_event` is true at any moment in it, including at its start. `waiting` is true while the window runs. If it ends unsatisfied, `timed_out` becomes true and stays true until `expected_event` becomes true (the late event) or a new trigger starts another window. |
| FUNCTION_TYPE_DEBOUNCE | 24 | Changes its output only after the input has remained stable for a configured duration. A change of `input` reaches `output` once `input` has kept the new value for `duration`; a change back before then cancels it. One duration applies to both edges. `pending` is true while `input` differs from `output`. |
| FUNCTION_TYPE_ELAPSED_TIME | 25 | A stopwatch: reports the time accumulated while its run input is true. `elapsed_time` (milliseconds) grows while `run` is true and keeps its value while `run` is false, so a later true resumes it. A rising edge of `reset` sets it to zero, and it keeps running if `run` is true. `running` follows `run`. |
| FUNCTION_TYPE_SCHEDULE | 26 | Indicates whether the current time falls within a weekly schedule, in the device&#39;s local time. A window starts at `start_time` on each of the selected `days` and ends at `end_time`, the start included and the end not. Times are HH:MM, two-digit hours and minutes from 00:00 to 23:59. An end before the start ends on the next day, and an end equal to the start makes the window 24 hours. `active` is true while `enabled` and inside a window. `next_transition` is the local time of the next change of `active`, as an ISO 8601 date-time with its UTC offset, or empty when there&#39;s none (disabled, no days, or an invalid time). |
| FUNCTION_TYPE_PART_FOR_TASK | 40 | Resolves the part associated with a task. |
| FUNCTION_TYPE_IS_PART_OF_TYPE | 50 | Evaluates whether a part matches a specified part type. |
| FUNCTION_TYPE_CLOSEST_WORKABLE_TASK | 51 | Resolves the closest task run an actor can work on now (cobotar/Authoring#21). The actor is the function&#39;s actor_id, or the worker wearing the device when it&#39;s empty. Its workable task runs come in groups, tried in order as the context slots&#39; run selections (ARRunSelection) order them: 1. its IN_PROGRESS and SUSPENDED task runs; 2. its READY task runs it can do (TaskRun.can_do); 3. with selection ACTIONABLE (the default; not ASSIGNED), READY task runs of another actor or of none that it is a feasible candidate for and whose task may be reassigned. A robot actor doesn&#39;t take over tasks, so for it ACTIONABLE is ASSIGNED. The result (task_run_id, found) is the task run of the first group that has one whose location is closest to reference_location, or, when that&#39;s empty, to the actor: a worker&#39;s head (the device&#39;s camera), or a robot&#39;s base frame; without a known reference there is no result, so a robot is never measured from the viewer. A task run&#39;s location is its task&#39;s product target (TaskTarget.product), placed as Target highlight places it: its local_target through the sequence frames and the process-run origin (process-local poses, cobotar/protocol#50). A task without a product target (only a container or resource target) has no location and doesn&#39;t count, nor does one whose target can&#39;t be placed yet. Only the active process runs of the station or cell the AR config is bound to are searched, as for the context slots. The task definition follows from the task run, so the function doesn&#39;t output it. |
| FUNCTION_TYPE_STRING_FORMAT_1 | 60 | Formats a string using one replacement value. |
| FUNCTION_TYPE_STRING_FORMAT_2 | 61 | Formats a string using two replacement values. |
| FUNCTION_TYPE_STRING_EMPTY | 62 | Evaluates whether a string is empty. |
| FUNCTION_TYPE_INT_FORMAT | 70 | Formats an integer as a string. |
| FUNCTION_TYPE_INT_COMPARE | 71 | Compares two integer values. |
| FUNCTION_TYPE_FLOAT_FORMAT | 80 | Formats a single-precision floating-point value as a string. |
| FUNCTION_TYPE_FLOAT_COMPARE | 81 | Compares two single-precision floating-point values. |
| FUNCTION_TYPE_DOUBLE_FORMAT | 90 | Formats a double-precision floating-point value as a string. |
| FUNCTION_TYPE_DOUBLE_COMPARE | 91 | Compares two double-precision floating-point values. |
| FUNCTION_TYPE_AND | 100 | Evaluates the logical conjunction of two boolean values. |
| FUNCTION_TYPE_OR | 101 | Evaluates the logical disjunction of two boolean values. |
| FUNCTION_TYPE_NOT | 102 | Negates a boolean value. |
| FUNCTION_TYPE_ROBOT_CONFIGURABLE_INPUT | 120 | Reads a configured robot input. |
| FUNCTION_TYPE_ROBOT_CONFIGURABLE_OUTPUT | 121 | Reads a configured robot output. |
| FUNCTION_TYPE_ROBOT_ANCHOR | 122 | Outputs the anchor of one of a robot&#39;s frames (e.g. its base, end effector or tool center point), following the robot that its robot property resolves to. |
| FUNCTION_TYPE_ROBOT_STATE | 123 | Outputs a robot&#39;s state (robot.v1.RobotState). |










<a name="ar_v1_function_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/function_definition.proto



<a name="ar-v1-FunctionDefinition"></a>

### FunctionDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identity of this immutable built-in definition revision. |
| key | [string](#string) |  | Stable logical identity shared by every revision of this definition. |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [FunctionType](#ar-v1-FunctionType) |  |  |
| group | [FunctionGroup](#ar-v1-FunctionGroup) |  |  |
| revision | [uint64](#uint64) |  | Monotonic revision of the externally visible definition contract. |
| status | [common.v1.CatalogStatus](#common-v1-CatalogStatus) |  | How far the definition can be relied on (cobotar/protocol#40). |
| status_issue | [string](#string) |  | The issue that keeps the definition from ACTIVE, e.g. &#34;cobotar/HoloCobotAR#25&#34;: required unless the status is ACTIVE. |
| properties | [common.v1.PropertyTemplate](#common-v1-PropertyTemplate) | repeated |  |
| execution | [ExecutionContract](#ar-v1-ExecutionContract) |  |  |
| resource_requirements | [resources.v1.ConsumerResourceRequirement](#resources-v1-ConsumerResourceRequirement) | repeated |  |






<a name="ar-v1-FunctionDefinitions"></a>

### FunctionDefinitions
The catalog service additionally enforces that revisions sharing a key also
share a type, and that at most one revision per key/type is ACTIVE or
EXPERIMENTAL.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [FunctionDefinition](#ar-v1-FunctionDefinition) | repeated |  |








<a name="ar-v1-FunctionGroup"></a>

### FunctionGroup


| Name | Number | Description |
| ---- | ------ | ----------- |
| FUNCTION_GROUP_UNSPECIFIED | 0 |  |
| FUNCTION_GROUP_GENERAL | 1 | Functions that do not yet fit a more specific domain. |
| FUNCTION_GROUP_ROBOT | 2 | Functions that read or evaluate robot-specific information. |
| FUNCTION_GROUP_TASK | 3 | Functions that resolve or evaluate task and process information. |
| FUNCTION_GROUP_ENVIRONMENT | 4 | Functions that evaluate the surrounding work environment. |
| FUNCTION_GROUP_OPERATOR | 5 | Functions that resolve or evaluate operator-specific information. |
| FUNCTION_GROUP_SPATIAL | 6 | Functions that evaluate positions, movement, distance, or geometry. |
| FUNCTION_GROUP_LOGIC | 7 | Boolean operations and predicates. |
| FUNCTION_GROUP_DATA | 8 | Formatting, conversion, parsing, and other value transformations. |
| FUNCTION_GROUP_TEMPORAL | 9 | Functions related to durations, timing, and schedules. |










<a name="ar_v1_presentation_strategy-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## ar/v1/presentation_strategy.proto



<a name="ar-v1-AssistancePresentationRule"></a>

### AssistancePresentationRule
Describes how one communicative assistance semantic is presented across
authored fidelity landmarks.

Example:
SHOW_TARGET_POSITION:
  LOW  -&gt; target_overview
  HIGH -&gt; target_pose


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| semantic | [AssistanceSemantic](#ar-v1-AssistanceSemantic) |  |  |
| anchors | [PresentationFidelityAnchor](#ar-v1-PresentationFidelityAnchor) | repeated |  |






<a name="ar-v1-PresentationFidelityAnchor"></a>

### PresentationFidelityAnchor
A discrete authored landmark for satisfying one AssistanceSemantic.

target_coverage is local to the owning AssistancePresentationRule. It should
not be interpreted as a global assistance/expertise score.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| fidelity | [PresentationFidelity](#ar-v1-PresentationFidelity) |  |  |
| target_coverage | [double](#double) |  |  |
| presentations | [PresentationRolePreset](#ar-v1-PresentationRolePreset) | repeated |  |






<a name="ar-v1-PresentationRole"></a>

### PresentationRole
A role is a reusable slot in a PresentationStrategy.

Examples:
  target_overview
  target_pose
  task_instruction
  task_complete

Roles do not reference concrete ARConfig entities. PresentationBinding
performs that mapping for each ARConfig using the strategy.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| required_semantics | [AssistanceSemantic](#ar-v1-AssistanceSemantic) | repeated | Assistance semantics that an implementation of this role must support.

For Feedback, these are checked against FeedbackDefinition.capabilities. Action compatibility may initially also depend on ActionDefinition.type until semantic Action capabilities are introduced. |
| default_feedback_definition_id | [string](#string) | optional | Default implementation created by reconciliation when the role has no compatible explicit binding. It names an ACTIVE definition whose generation isn&#39;t AUTHOR_ONLY, and is created as DefinitionGeneration says: its context inputs mirror the config&#39;s input slots, a robot definition is linked to the config&#39;s robot slot, and a definition that needs a frame is anchored to `&lt;environment&gt;` (cobotar/protocol#8). |
| default_action_definition_id | [string](#string) | optional |  |






<a name="ar-v1-PresentationRolePreset"></a>

### PresentationRolePreset
Configures one strategy role at a particular fidelity anchor.

role_key references PresentationRole.key in the same strategy.
Cross-message validation is performed by the backend.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| role_key | [string](#string) |  |  |
| properties | [PropertyValueAssignment](#ar-v1-PropertyValueAssignment) | repeated | Desired adaptive values for the AR content bound to this role.

The backend/runtime must validate that each key exists for the bound implementation, has a compatible PropertyType, and is permitted to adapt. |






<a name="ar-v1-PresentationStrategies"></a>

### PresentationStrategies



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [PresentationStrategy](#ar-v1-PresentationStrategy) | repeated |  |






<a name="ar-v1-PresentationStrategy"></a>

### PresentationStrategy
PresentationStrategy can be used by ARConfigs. One strategy can be used by multiple ARConfigs.
A PresentationStrategy should define:
 - WHAT representation / fidelity
ARConfig defaults
 - visual language / styling
Feedback adaptation envelope
 - what this particular Feedback may change


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| key | [string](#string) |  | Stable machine-readable identifier, useful for seeded/default strategies. Example: &#34;adaptive_assembly_default&#34;. |
| roles | [PresentationRole](#ar-v1-PresentationRole) | repeated |  |
| rules | [AssistancePresentationRule](#ar-v1-AssistancePresentationRule) | repeated |  |






<a name="ar-v1-PresentationStrategyAdd"></a>

### PresentationStrategyAdd



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |






<a name="ar-v1-PropertyValueAssignment"></a>

### PropertyValueAssignment
Assigns a desired value to a property identified by its stable,
type-level PropertyDefinition.key.

This does not reference a concrete PropertyInstance. The active ARConfig
resolves property_key against the Feedback or Action currently bound to
the presentation role.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| property_key | [string](#string) |  |  |
| value | [common.v1.PropertyValue](#common-v1-PropertyValue) |  |  |








<a name="ar-v1-PresentationFidelity"></a>

### PresentationFidelity


| Name | Number | Description |
| ---- | ------ | ----------- |
| PRESENTATION_FIDELITY_UNSPECIFIED | 0 |  |
| PRESENTATION_FIDELITY_LOW | 1 |  |
| PRESENTATION_FIDELITY_MEDIUM | 2 |  |
| PRESENTATION_FIDELITY_HIGH | 3 |  |










<a name="common_v1_enums-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/enums.proto





<a name="common-v1-CollaborationMode"></a>

### CollaborationMode


| Name | Number | Description |
| ---- | ------ | ----------- |
| COLLABORATION_MODE_UNSPECIFIED | 0 |  |
| COLLABORATION_MODE_HUMAN_ONLY | 1 |  |
| COLLABORATION_MODE_ROBOT_ONLY | 2 |  |
| COLLABORATION_MODE_SEQUENTIAL_HRC | 3 |  |
| COLLABORATION_MODE_SIMULTANEOUS_HRC | 4 |  |



<a name="common-v1-ResourceStatus"></a>

### ResourceStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| RESOURCE_STATUS_UNSPECIFIED | 0 |  |
| RESOURCE_STATUS_AVAILABLE | 1 |  |
| RESOURCE_STATUS_UNAVAILABLE | 2 |  |
| RESOURCE_STATUS_DISABLED | 3 |  |
| RESOURCE_STATUS_MAINTENANCE | 4 |  |



<a name="common-v1-SafetyRelevance"></a>

### SafetyRelevance
SafetyRelevance indicates how safety-critical a task, action, or capability is.

This value helps systems determine:
- whether additional validation or confirmation is required
- what actor permissions or certifications are needed
- whether supervision or restricted execution policies apply
- how prominently the task should be displayed or highlighted in UIs

Safety relevance does NOT necessarily mean the task is dangerous,
but rather the potential consequences if the task is performed
incorrectly or skipped.

The levels are intentionally coarse to keep authoring simple while
still allowing meaningful safety-aware behavior.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SAFETY_RELEVANCE_UNSPECIFIED | 0 | Default value when safety relevance has not yet been determined.

Systems should typically treat this conservatively, often equivalent to MEDIUM unless explicitly overridden. |
| SAFETY_RELEVANCE_LOW | 1 | Minimal safety impact.

Errors are unlikely to cause harm to people, equipment, or product integrity.

Examples: - wiping a surface - organizing components - non-critical visual checks

Typically requires no special permissions or confirmations. |
| SAFETY_RELEVANCE_MEDIUM | 2 | Moderate safety impact.

Mistakes may affect product quality or create minor risk to equipment or operators.

Examples: - positioning components - inserting non-critical parts - non-torque-sensitive operations

Systems may require basic validation or confirmation. |
| SAFETY_RELEVANCE_HIGH | 3 | High safety impact.

Incorrect execution may lead to equipment damage, significant product defects, or operator risk.

Examples: - torque-controlled fastening - applying significant force - electrical assembly steps

Systems may enforce stricter validation, tool feedback, or actor capability checks. |
| SAFETY_RELEVANCE_CRITICAL | 4 | Safety-critical operations.

Incorrect execution may pose serious risk to human safety, regulatory compliance, or system integrity.

Examples: - safety-critical fasteners - interacting with safety systems - hazardous energy isolation steps - operations requiring certified personnel

Systems should require strict validation, restricted actor permissions, and explicit confirmation before completion. |










<a name="capability_v1_actor_constraint-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/actor_constraint.proto



<a name="capability-v1-ActorConstraint"></a>

### ActorConstraint



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| allowed_actor_kinds | [common.v1.ActorKind](#common-v1-ActorKind) | repeated |  |
| collaboration_mode | [common.v1.CollaborationMode](#common-v1-CollaborationMode) |  |  |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated |  |















<a name="capability_v1_capability_profile-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/capability_profile.proto



<a name="capability-v1-CapabilityProfile"></a>

### CapabilityProfile



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| min_force_n | [double](#double) |  |  |
| max_force_n | [double](#double) |  |  |
| min_torque_nm | [double](#double) |  |  |
| max_torque_nm | [double](#double) |  |  |
| repeatability_mm | [double](#double) |  |  |
| max_payload_g | [double](#double) |  |  |
| min_grip_width_mm | [double](#double) |  |  |
| max_grip_width_mm | [double](#double) |  |  |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated |  |















<a name="capability_v1_skill_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/skill_definition.proto



<a name="capability-v1-SkillDefinition"></a>

### SkillDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| domain | [SkillDomain](#capability-v1-SkillDomain) |  |  |
| tool_roles | [ToolRole](#capability-v1-ToolRole) | repeated | The tool roles of the tools the skill is about, e.g. torque tools for tightening fasteners. |
| safety_relevance | [common.v1.SafetyRelevance](#common-v1-SafetyRelevance) |  |  |
| default_validity_policy | [ValidityPolicyRef](#capability-v1-ValidityPolicyRef) |  | default validity policy |
| standard_worker_skill | [bool](#bool) |  | Automatically add this skill to a worker when the worker is created |
| intrinsic_tool_roles | [ToolRole](#capability-v1-ToolRole) | repeated | The tool roles an actor with this skill fills itself, without a tool, e.g. an operator&#39;s hands grip, position and align components, and their eyes inspect them. A task&#39;s tool requirement needs no tool for an actor whose skills cover its roles this way, unless it asks for properties, capability or particular tools (see ToolRequirement). |






<a name="capability-v1-SkillDefinitions"></a>

### SkillDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [SkillDefinition](#capability-v1-SkillDefinition) | repeated |  |








<a name="capability-v1-SkillDomain"></a>

### SkillDomain
SkillDomain classifies a skill according to the type of work it primarily
represents. Domains are used for:
- organizing skills in UIs and editors
- filtering skills during task authoring
- reasoning about capabilities during planning and assignment

A domain does NOT define the exact operation itself (that is done by the
skill), but rather the general category of work the skill belongs to.

Domains should remain stable and relatively few in number, since they
typically appear in filters, dashboards, and analytics.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SKILL_DOMAIN_UNSPECIFIED | 0 | Default value when the domain is unknown or not yet assigned. |
| SKILL_DOMAIN_HANDLING | 1 | General physical handling of parts, tools, or materials.

Examples: - gripping or stabilizing a workpiece - positioning a component - moving or placing a part - cleaning or wiping surfaces

This domain typically involves manipulation rather than modification. |
| SKILL_DOMAIN_ASSEMBLY | 2 | Mechanical assembly operations that combine components into an assembly.

Examples: - inserting components - aligning parts - mounting subassemblies - press-fitting components

Assembly usually precedes fastening or validation steps. |
| SKILL_DOMAIN_FASTENING | 3 | Operations involving threaded fasteners or torque-controlled joining.

Examples: - tightening bolts or screws - loosening fasteners - torque verification

This domain is separated from general assembly because fastening frequently requires specialized tools, torque control, and validation. |
| SKILL_DOMAIN_INSPECTION | 4 | Inspection, verification, and quality assurance activities.

Examples: - visual inspection - detecting part presence - measuring dimensions - verifying assembly completion

These skills are often used for validation steps within processes. |
| SKILL_DOMAIN_ELECTRICAL | 5 | Tasks involving electrical or electronic components and systems.

Examples: - connecting electrical components - handling ESD-sensitive parts - interacting with electrical assemblies or wiring

This domain may impose additional safety or handling constraints. |
| SKILL_DOMAIN_COLLABORATION | 6 | Skills related to coordination between multiple actors.

Examples: - human–robot collaboration - synchronized operations - shared workspace interactions

These skills are important when tasks involve cooperation between humans, robots, or automated equipment. |
| SKILL_DOMAIN_SAFETY | 7 | Safety-critical skills required to safely perform certain operations.

Examples: - interacting with safety systems - operating within guarded environments - acknowledging safety procedures

These skills may represent certifications or required training. |
| SKILL_DOMAIN_ROBOT_OPERATION | 8 | Skills related to operating, supervising, or interacting with robots.

Examples: - executing robot motion - supervising automated tasks - operating robot interfaces

This domain is particularly relevant in human-robot collaboration environments. |



<a name="capability-v1-ToolRole"></a>

### ToolRole


| Name | Number | Description |
| ---- | ------ | ----------- |
| TOOL_ROLE_UNSPECIFIED | 0 |  |
| TOOL_ROLE_GRIP_WORKPIECE | 1 |  |
| TOOL_ROLE_POSITION_COMPONENT | 2 |  |
| TOOL_ROLE_ALIGN_COMPONENT | 3 |  |
| TOOL_ROLE_APPLY_TORQUE | 4 |  |
| TOOL_ROLE_APPLY_LINEAR_FORCE | 5 |  |
| TOOL_ROLE_MEASURE_DIMENSION | 6 |  |
| TOOL_ROLE_DETECT_PRESENCE | 7 |  |
| TOOL_ROLE_DISPENSE_MATERIAL | 8 |  |
| TOOL_ROLE_EXECUTE_MOTION | 9 |  |
| TOOL_ROLE_SAFETY_INTERACTION | 10 |  |
| TOOL_ROLE_HANDLE_ESD | 11 |  |
| TOOL_ROLE_VISUAL_INSPECTION | 12 |  |
| TOOL_ROLE_WIPE_CLEAN | 13 |  |










<a name="capability_v1_tool_requirement-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/tool_requirement.proto



<a name="capability-v1-ToolRequirement"></a>

### ToolRequirement
ToolRequirement says what a task needs to be done with: the roles a tool
has to fill, and the properties and capability it must have.

An actor can fill the roles itself when the intrinsic tool roles of its
skills (SkillDefinition.intrinsic_tool_roles) cover every role and the
requirement asks for nothing more, i.e. no required_properties, minimum_capability or
allowed_tool_definition_ids: an operator positions or aligns a component by
hand. Otherwise the actor needs a tool instance whose definition has the
roles, properties and capability, and whose actor_kind fits the actor, e.g.
ESD tweezers for an ESD-sensitive part, or a robot&#39;s gripper.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| roles | [ToolRole](#capability-v1-ToolRole) | repeated |  |
| required_properties | [ToolProperty](#capability-v1-ToolProperty) | repeated |  |
| minimum_capability | [CapabilityProfile](#capability-v1-CapabilityProfile) |  |  |
| allowed_tool_definition_ids | [string](#string) | repeated |  |








<a name="capability-v1-ToolProperty"></a>

### ToolProperty


| Name | Number | Description |
| ---- | ------ | ----------- |
| TOOL_PROPERTY_UNSPECIFIED | 0 |  |
| TOOL_PROPERTY_TORQUE_CONTROLLED | 1 |  |
| TOOL_PROPERTY_ESD_SAFE | 2 |  |
| TOOL_PROPERTY_INSULATED | 3 |  |
| TOOL_PROPERTY_COLLABORATIVE_SAFE | 4 |  |
| TOOL_PROPERTY_CALIBRATED | 5 |  |
| TOOL_PROPERTY_QUICK_CHANGE | 6 |  |










<a name="capability_v1_validity_policy-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## capability/v1/validity_policy.proto



<a name="capability-v1-ValidityPolicies"></a>

### ValidityPolicies



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ValidityPolicy](#capability-v1-ValidityPolicy) | repeated |  |






<a name="capability-v1-ValidityPolicy"></a>

### ValidityPolicy



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| version | [string](#string) |  |  |















<a name="common_v1_clone-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/clone.proto



<a name="common-v1-CloneMessage"></a>

### CloneMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| original_id | [string](#string) |  | Id of the entity to be deleted |
| name | [string](#string) |  | Optional name override for the clone. |
| icon | [string](#string) |  | Optional icon override for the clone. |
| description | [string](#string) |  | Optional description override for the clone. |
| idempotency_key | [string](#string) |  | Optional client-generated key to make retries safe. |















<a name="common_v1_delete-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/delete.proto



<a name="common-v1-DeleteMessage"></a>

### DeleteMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Id of the entity to be deleted |
| message | [string](#string) |  | Optional message |















<a name="common_v1_display_text-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/display_text.proto



<a name="common-v1-DisplayText"></a>

### DisplayText



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| title | [string](#string) |  |  |
| description | [string](#string) |  |  |
| operator_instruction | [string](#string) |  |  |















<a name="common_v1_empty-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/empty.proto



<a name="common-v1-EmptyMessage"></a>

### EmptyMessage
















<a name="common_v1_external_references-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/external_references.proto



<a name="common-v1-ExternalReference"></a>

### ExternalReference
ExternalReference identifies an entity in another system, e.g. the Fusion
document and component a part was exported from. system names the other
system (e.g. &#34;fusion360&#34;) and external_id the entity there; both are
required, since the pair is what an import matches earlier imports by
(product.v1.ImportProduct).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| system | [string](#string) |  |  |
| external_id | [string](#string) |  |  |
| url | [string](#string) |  |  |















<a name="common_v1_get-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/get.proto



<a name="common-v1-GetByFieldMessage"></a>

### GetByFieldMessage
Used to retrieve entities which have a field with the given value. The actual field is determined by the subject, e.g. robot.field.driver


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| value | [string](#string) |  |  |






<a name="common-v1-GetByIdMessage"></a>

### GetByIdMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| ids | [string](#string) | repeated |  |






<a name="common-v1-GetMessage"></a>

### GetMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| revision | [uint64](#uint64) | optional | The revision to get, for entities with revisions (cobotar/protocol#19): process recipes and part definitions at that revision, and sequence and task definitions at that revision of their recipe. Without it, the current version is returned. The backend keeps the current revision and the revisions that runs use (see ProcessRunDefinitions); a request for another revision fails, and clients then fall back to the current version. Entities without revisions refuse it. |















<a name="common_v1_log-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/log.proto



<a name="common-v1-LogAttribute"></a>

### LogAttribute
Structured attribute associated with a log record.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [LogAttributeValue](#common-v1-LogAttributeValue) |  |  |






<a name="common-v1-LogAttributeValue"></a>

### LogAttributeValue
Typed value attached to a log record.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| string_value | [string](#string) |  |  |
| bool_value | [bool](#bool) |  |  |
| int_value | [int64](#int64) |  |  |
| double_value | [double](#double) |  |  |
| bytes_value | [bytes](#bytes) |  |  |






<a name="common-v1-LogException"></a>

### LogException
Exception/error information when applicable.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [string](#string) |  |  |
| message | [string](#string) |  |  |
| stack_trace | [string](#string) |  |  |






<a name="common-v1-LogRecord"></a>

### LogRecord
A structured diagnostic log record.

The structure is inspired by the OpenTelemetry LogRecord model while
remaining convenient for NATS/protobuf applications.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| timestamp | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Time at which the application created the log record. |
| severity | [LogSeverity](#common-v1-LogSeverity) |  | string severity_text = 5; |
| body | [string](#string) |  | Human-readable log message. |
| resource | [LogResource](#common-v1-LogResource) |  |  |
| attributes | [LogAttribute](#common-v1-LogAttribute) | repeated |  |
| source | [LogSource](#common-v1-LogSource) |  |  |
| exception | [LogException](#common-v1-LogException) |  |  |
| logger_name | [string](#string) |  | Logger/category name, such as a Go slog logger name or C# category. |
| sequence_number | [uint64](#uint64) |  | Optional monotonically increasing client-local sequence number. |






<a name="common-v1-LogRecords"></a>

### LogRecords



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [LogRecord](#common-v1-LogRecord) | repeated |  |






<a name="common-v1-LogResource"></a>

### LogResource
Identifies the application or component that produced the record.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| service_name | [string](#string) |  |  |
| service_version | [string](#string) |  |  |
| service_instance_id | [string](#string) |  |  |
| environment | [string](#string) |  |  |
| application_type | [string](#string) |  | Examples: backend, web, unity, importer, robot-driver. |






<a name="common-v1-LogSource"></a>

### LogSource
Source-code location when available.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| file | [string](#string) |  |  |
| line | [int32](#int32) |  |  |
| function | [string](#string) |  |  |








<a name="common-v1-LogSeverity"></a>

### LogSeverity
Severity of a diagnostic log record.

This deliberately describes technical diagnostic severity, not domain-event
importance or process-run issue severity.

| Name | Number | Description |
| ---- | ------ | ----------- |
| LOG_SEVERITY_UNSPECIFIED | 0 |  |
| LOG_SEVERITY_TRACE | 1 |  |
| LOG_SEVERITY_DEBUG | 2 |  |
| LOG_SEVERITY_INFO | 3 |  |
| LOG_SEVERITY_WARN | 4 |  |
| LOG_SEVERITY_ERROR | 5 |  |
| LOG_SEVERITY_FATAL | 6 |  |










<a name="common_v1_ref-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/ref.proto



<a name="common-v1-NamedRef"></a>

### NamedRef



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |






<a name="common-v1-Ref"></a>

### Ref



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |















<a name="common_v1_time-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## common/v1/time.proto



<a name="common-v1-EstimatedDuration"></a>

### EstimatedDuration



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| nominal_seconds | [int32](#int32) |  | Expected time in seconds |
| min_seconds | [int32](#int32) |  | Expected lower bound in seconds |
| max_seconds | [int32](#int32) |  | Expected upper bound in seconds |






<a name="common-v1-TimeWindow"></a>

### TimeWindow



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| start | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| end | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |















<a name="geometry_v1_local_target-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/local_target.proto



<a name="geometry-v1-LocalTarget"></a>

### LocalTarget
A pose relative to an anchor: the position and orientation of a frame in
the frame the anchor names. What an anchor may name depends on where the
target is used. In a process recipe (SequenceDefinition.local_target and
ProductTarget.local_target) it names a process-local frame: `&lt;process&gt;`,
`&lt;parent&gt;` or an ancestor sequence (cobotar/protocol#50, see
process.v1.SequenceDefinition.local_target).

An omitted position is the anchor&#39;s origin, and an omitted orientation is
the identity. A present orientation is a unit quaternion (its squared
length is within 0.001 of 1); an all-zero one is refused rather than read as
the identity.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| anchor | [Anchor](#geometry-v1-Anchor) |  |  |
| position | [Point](#geometry-v1-Point) |  |  |
| orientation | [Quad](#geometry-v1-Quad) |  |  |















<a name="geometry_v1_wrench-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/wrench.proto



<a name="geometry-v1-Wrench"></a>

### Wrench



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| force | [Vector3](#geometry-v1-Vector3) |  |  |
| torque | [Vector3](#geometry-v1-Vector3) |  |  |















<a name="geometry_v1_zone-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## geometry/v1/zone.proto



<a name="geometry-v1-ZoneDefinition"></a>

### ZoneDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| points | [Point](#geometry-v1-Point) | repeated |  |






<a name="geometry-v1-ZoneDefinitions"></a>

### ZoneDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ZoneDefinition](#geometry-v1-ZoneDefinition) | repeated |  |















<a name="variance_v1_variant_condition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## variance/v1/variant_condition.proto



<a name="variance-v1-AxisCondition"></a>

### AxisCondition
AxisCondition holds when a configuration&#39;s option on the axis is one of
option_ids, e.g. &#34;connectivity: wifi, wifi_bt&#34;.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| axis_id | [string](#string) |  |  |
| option_ids | [string](#string) | repeated |  |






<a name="variance-v1-VariantCondition"></a>

### VariantCondition
VariantCondition holds when every one of its axis conditions holds, e.g.
&#34;connectivity: wifi, wifi_bt&#34; and &#34;memory: 32gb&#34;. An empty condition always
holds.

Applicability is one condition, and it is inherited (cobotar/protocol#32):
an assembly node applies when its own condition and every ancestor&#39;s hold,
and a sequence or task when its own condition, every ancestor sequence&#39;s and
the recipe&#39;s include condition hold. A condition only needs to say what its
ancestors don&#39;t already say.

There is no &#34;or&#34; across axes. Express one with a derived axis that names
the reason (VariantAxis.derivation), or with two nodes. Lists of conditions
are used only where &#34;any of&#34; is meant: exclusions.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| all_of | [AxisCondition](#variance-v1-AxisCondition) | repeated |  |















<a name="process_v1_sequence_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## process/v1/sequence_definition.proto



<a name="process-v1-SequenceDefinition"></a>

### SequenceDefinition
SequenceDefinition represents a unit of control flow within a process recipe.

A sequence groups either:
  - child sequences (for orchestration / structure), or
  - child tasks (for executable work)

but not both at the same time.

This separation ensures clear execution semantics and simplifies runtime
scheduling, validation, and UI representation.

Sequences form a hierarchical tree starting from a root sequence and are
evaluated by the runtime according to the specified operator.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Unique identifier for the sequence definition. |
| name | [string](#string) |  | Human-readable name used in UI and authoring tools. |
| icon | [string](#string) |  | Optional icon representing the sequence in UI contexts. |
| description | [string](#string) |  | Optional textual description of the sequence purpose or behavior. |
| sequence_number | [int32](#int32) |  | Ordering hint used to sort sibling sequences during generation and execution. Lower values are executed earlier for ORDERED sequences. |
| parent_sequence_id | [string](#string) |  | Identifier of the parent sequence in the hierarchy. Empty for root sequence. |
| operator | [SequenceOperator](#process-v1-SequenceOperator) |  | Defines how child elements (sequences or tasks) are executed and combined. |
| child_sequence_ids | [string](#string) | repeated | Child sequence references used when this sequence acts as an orchestration node. Only one of child_sequence_ids or child_task_ids should be populated. |
| child_task_ids | [string](#string) | repeated | Child task references used when this sequence is a leaf execution node. Only one of child_sequence_ids or child_task_ids should be populated. |
| local_target | [geometry.v1.LocalTarget](#geometry-v1-LocalTarget) |  | The sequence&#39;s frame: a pose in the frame its anchor names (cobotar/protocol#50). Its child sequences and tasks are placed in this frame when they name `&lt;parent&gt;`, or name no anchor.

Process-local anchors, used by sequences and by ProductTarget.local_target, always with frame &#34;origin&#34;: - `&lt;process&gt;`: the process-run origin, where the root frame of the recipe&#39;s product sits (see runtime.v1.ProcessRun.frame). - `&lt;parent&gt;`: the frame of the immediate containing sequence, i.e. the parent sequence of a sequence, or the sequence that lists a task in its child_task_ids. The root sequence has none. - a sequence definition ID: the frame of that sequence, which has to be an ancestor on this sequence&#39;s (or task&#39;s) direct line to the root sequence. Siblings, descendants, the sequence itself and sequences outside the recipe are invalid. An omitted anchor, or an omitted local_target, means `&lt;parent&gt;`, and `&lt;process&gt;` for the root sequence. An omitted local_target is the identity in that frame. Other references, e.g. a product node ID as the frame of an anchor without a reference, are invalid and refused; they have no defined meaning.

Below the process-run origin, positions are in mm and orientations in the frame of the recipe&#39;s product (ProcessRecipe.product_definition_id): the frame in which its root AssemblyNode.local_pose is given. An assembly node&#39;s pose is relative to its parent node, so a target taken from a node&#39;s pose is relative to the frame of that node&#39;s parent: a generator anchors it to the sequence whose frame is that node&#39;s parent&#39;s frame, or composes the poses up to the anchor it names. Clients convert to their own units and axes once, at the process-run origin, with the axes the product&#39;s model declares. A recipe without a product uses mm, right-handed with &#43;Z up.

A pose resolves as: environment (station or cell) -&gt; optional container instance -&gt; optional slot -&gt; process-run origin (`&lt;process&gt;`) -&gt; root sequence -&gt; child sequences -&gt; task target, each step applying the next local_target in the frame its anchor names. The checks that span several definitions are the recipe&#39;s (see ProcessRecipe), with these rule IDs in service.v1.ValidationViolation.rule_id: - `process_pose.anchor_not_ancestor`: a sequence ID that isn&#39;t an ancestor on the direct line, e.g. a sibling, a descendant, a sequence of another branch or of another recipe; - `process_pose.sequence_cycle`: the parent sequences form a cycle; - `process_pose.parent_mismatch`: parent_sequence_id and the parent&#39;s child_sequence_ids disagree, or a sequence without parent_sequence_id isn&#39;t the recipe&#39;s root sequence; - `process_pose.task_owner_missing`: a task that no sequence of the recipe lists in child_task_ids, so `&lt;parent&gt;` has no meaning; - `process_pose.task_owner_ambiguous`: a task that several sequences list. |
| optional | [bool](#bool) |  | Indicates whether this sequence is optional and may be skipped during execution. |
| can_bulk_complete | [bool](#bool) |  | Indicates whether all child tasks in this sequence can be completed in bulk. |
| applicability | [variance.v1.VariantCondition](#variance-v1-VariantCondition) |  | The sequence applies when this condition, every ancestor sequence&#39;s and the recipe&#39;s include condition hold. Empty means it applies wherever its parent does. Its axes are axes of the recipe&#39;s product. |






<a name="process-v1-SequenceDefinitions"></a>

### SequenceDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [SequenceDefinition](#process-v1-SequenceDefinition) | repeated |  |








<a name="process-v1-SequenceOperator"></a>

### SequenceOperator
Defines how the children of a SequenceDefinition are executed and how the
sequence determines completion.

A sequence should contain either child sequences or child tasks, but not both.
Use nested sequences to separate orchestration structure from executable task groups.

| Name | Number | Description |
| ---- | ------ | ----------- |
| SEQUENCE_OPERATOR_UNSPECIFIED | 0 | Default / undefined behavior.

Should normally not appear in valid process definitions. Runtimes may treat this as SEQUENCE for backward compatibility or reject the recipe during validation. |
| SEQUENCE_OPERATOR_ORDERED | 1 | Children execute sequentially in the order they are defined.

Each child starts only after the previous child has completed. The sequence completes when the final child completes.

Example: Pick part → Align part → Fasten part → Inspect assembly |
| SEQUENCE_OPERATOR_PARALLEL | 2 | All children may execute concurrently.

The runtime may start all children at the same time if resources allow. The sequence completes only when all children have completed.

This operator is commonly used for human-robot collaboration or when multiple independent tasks can be performed in parallel.

Example: Robot holds component Human installs screws Vision system verifies alignment |
| SEQUENCE_OPERATOR_EXCLUSIVE | 3 | Exactly one child is selected and executed.

The runtime chooses a single branch based on conditions such as: - variant configuration - resource availability - actor capabilities - runtime decision logic

The sequence completes when the selected child completes.

Example: Robot tightening procedure OR Human tightening procedure |
| SEQUENCE_OPERATOR_INCLUSIVE | 4 | One or more children may execute.

The runtime evaluates each child independently and may execute any subset of them based on conditions such as variant configuration, process parameters, or runtime state.

The sequence completes when all selected children have completed.

Example: Optional inspections: - Visual inspection - Torque verification - Leak test |










<a name="resources_v1_container_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/container_definition.proto



<a name="resources-v1-ContainerDefinition"></a>

### ContainerDefinition
ContainerDefinition describes a physical holder/carrier with one or more slots.

This unifies what used to be modeled separately as fixtures, kit trays, storage
bins, and trays/totes. The semantic differences are captured by ContainerType and
ContainerSlotType rather than by separate top-level resources.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identifier of the reusable container definition. |
| name | [string](#string) |  | Display name, e.g. &#34;Shelf Bin 01&#34;, &#34;Starter Kit Tray&#34;, or &#34;Motor Pallet&#34;. |
| icon | [string](#string) |  | UI icon representing the container. |
| description | [string](#string) |  | Human-readable description of the container&#39;s purpose. |
| type | [ContainerType](#resources-v1-ContainerType) |  | High-level category: storage, kit, tray, or fixture. |
| model_id | [string](#string) |  | Optional 3D model used in simulation, AR, and UI rendering. |
| slots | [ContainerSlotDefinition](#resources-v1-ContainerSlotDefinition) | repeated | Addressable places inside/on the container. |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated | Container-level constraints applying to the whole carrier. |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated | The entity in another system the container comes from, e.g. the Fusion document of a fixture design. An import (ImportContainer) updates the container with the same reference instead of creating another (cobotar/protocol#42). |






<a name="resources-v1-ContainerDefinitions"></a>

### ContainerDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ContainerDefinition](#resources-v1-ContainerDefinition) | repeated | List wrapper used for transport/query responses. |






<a name="resources-v1-ContainerSlotDefinition"></a>

### ContainerSlotDefinition
ContainerSlotDefinition describes one addressable place inside a container.

A slot is the thing that operators, robots, and AR guidance normally target.
Examples:
- a shelf bin in storage
- a logical slot in a kit
- a tray pocket
- a fixture nest / clamp position / pallet pocket


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identifier unique within the parent container definition. |
| name | [string](#string) |  | Human-readable slot name shown in UI and AR, e.g. &#34;Slot A&#34; or &#34;Motor Nest&#34;. |
| icon | [string](#string) |  | Optional icon override for UIs. If empty, the container icon may be reused. |
| description | [string](#string) |  | Optional longer description of the slot&#39;s purpose or usage constraints. |
| pose | [geometry.v1.Pose](#geometry-v1-Pose) |  | Pose of the slot in the container&#39;s frame, in mm: the frame of the container&#39;s model (model_id), with the axes its asset declares. It is where the frame of the item the slot holds sits: the root frame of a product, or the frame of a part&#39;s model (cobotar/protocol#42). |
| size | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Optional approximate extents of the slot, in mm along the axes of its pose, useful for UI, AR and planning. |
| type | [ContainerSlotType](#resources-v1-ContainerSlotType) |  | Semantic role of the slot, e.g. storage bin, kit slot, tray cell, or fixture slot. |
| supported_product_definition_ids | [string](#string) | repeated | Products that this slot explicitly supports holding/presenting. |
| supported_root_part_definition_ids | [string](#string) | repeated | Root assemblies/root parts that this slot supports. |
| supported_part_definition_ids | [string](#string) | repeated | Specific part definitions that this slot supports. |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated | Additional semantic/compatibility constraints such as orientation, handedness, or required variants. |
| supported_part_family_ids | [string](#string) | repeated | Part families (product.v1.PartFamily) whose members this slot supports, so a slot for a case accepts every colour without listing each part (cobotar/protocol#36). A part is supported when it&#39;s in supported_part_definition_ids or a member of one of these families; with both empty, the slot supports any part. |






<a name="resources-v1-ContainerSlotRef"></a>

### ContainerSlotRef
ContainerSlotRef points to a concrete slot on a concrete container instance.

This is the preferred task-planning reference for storage, kitting, tray, and
fixture interactions because it identifies both the physical carrier and the
addressable place inside it.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| container_instance_id | [string](#string) |  | Identifier of the container instance that owns the referenced slot. |
| slot_id | [string](#string) |  | Identifier of the slot definition within that container. |
| type | [ContainerSlotType](#resources-v1-ContainerSlotType) |  | Semantic kind of slot, used for interpretation, UI behavior, and routing. |








<a name="resources-v1-ContainerSlotType"></a>

### ContainerSlotType
ContainerSlotType classifies the semantic role of a slot within a container.

The slot type is what task planning, UI rendering, and robot/AR logic typically
interact with. For example, a tray and a fixture may both have slots, but their
semantics differ.

| Name | Number | Description |
| ---- | ------ | ----------- |
| CONTAINER_SLOT_TYPE_UNSPECIFIED | 0 |  |
| CONTAINER_SLOT_TYPE_STORAGE_BIN | 1 | A storage slot/bin used primarily as a source/sink location for material. |
| CONTAINER_SLOT_TYPE_KIT_SLOT | 2 | A logical slot in a kit used to collect and verify required contents. |
| CONTAINER_SLOT_TYPE_TRAY_CELL | 3 | A regular cell/pocket in a tray, tote, or carrier. |
| CONTAINER_SLOT_TYPE_FIXTURE_SLOT | 4 | A nest/clamp/jig/pallet position used to hold, present, or constrain a part/product. |



<a name="resources-v1-ContainerType"></a>

### ContainerType
ContainerType classifies physical holders/carriers used to store, stage, present,
or constrain products and parts in a station.

This unifies concepts that previously lived as separate resources such as storage
bins, kit trays, pallets, and fixtures. All of them are modeled as containers with
one or more addressable slots.

| Name | Number | Description |
| ---- | ------ | ----------- |
| CONTAINER_TYPE_UNSPECIFIED | 0 |  |
| CONTAINER_TYPE_STORAGE | 1 | A storage container used as a source/sink of material, e.g. shelf bin, drawer bin, tote, or rack bin. |
| CONTAINER_TYPE_KIT | 2 | A kit container used to collect the exact set of parts required for later work. |
| CONTAINER_TYPE_TRAY | 3 | A tray/tote/carrier with one or more regular cells or pockets. |
| CONTAINER_TYPE_FIXTURE | 4 | A workholding/presentation container such as a base, clamp, jig, or pallet. |










<a name="process_v1_task_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## process/v1/task_definition.proto



<a name="process-v1-ContainerTarget"></a>

### ContainerTarget



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| container_definition_id | [string](#string) |  | Generic container type, e.g. pallet, tray, jig, fixture, bin. |
| slot_id | [string](#string) |  | Optional slot definition within that container definition. |
| slot_type | [resources.v1.ContainerSlotType](#resources-v1-ContainerSlotType) |  | Semantic slot kind if known. |






<a name="process-v1-OrientationConstraint"></a>

### OrientationConstraint
Requires the observed orientation to be within an angular tolerance of the
orientation in TaskDefinition.target.product.local_target. The target pose
remains authoritative and is intentionally not duplicated here.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| angular_tolerance_degrees | [double](#double) | optional | Maximum angular difference from the target orientation. When omitted, the validating implementation may apply its configured default tolerance. |






<a name="process-v1-ProductTarget"></a>

### ProductTarget



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| node_id | [string](#string) |  | Assembly node occurrence the task acts on. |
| part_definition_id | [string](#string) |  | Optional denormalized helper. |
| local_target | [geometry.v1.LocalTarget](#geometry-v1-LocalTarget) |  | Where the task places or finds the occurrence: a pose in the frame of a process-local anchor, by default `&lt;parent&gt;`, the sequence that lists the task (cobotar/protocol#50). In mm in the frame of the recipe&#39;s product; see SequenceDefinition.local_target for the anchors, the defaults and how a pose resolves. The same holds for the targets of TaskDefinition.target, source, destination and TaskOverride.target. |






<a name="process-v1-QuantityRequirement"></a>

### QuantityRequirement
Amount of material or number of discrete items acted on by a task.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| amount | [double](#double) |  | Required amount. Must be finite and greater than zero. |
| unit | [string](#string) |  | Unit such as &#34;pcs&#34;, &#34;g&#34;, &#34;ml&#34;, or &#34;m&#34;. |






<a name="process-v1-ResourceTarget"></a>

### ResourceTarget
Generic authoring-time resource references.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| asset_definition_id | [string](#string) |  | Camera, feeder, HMI, sensor, conveyor, etc. |
| robot_definition_id | [string](#string) |  | Robot type required or referenced by the task. |
| container_definition_id | [string](#string) |  | Optional generic container used outside explicit workpiece targeting. |






<a name="process-v1-TaskConstraint"></a>

### TaskConstraint
A semantic condition that can be evaluated while executing or validating a
task. Exactly one constraint kind must be selected.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identifier within the task definition. |
| orientation | [OrientationConstraint](#process-v1-OrientationConstraint) |  |  |






<a name="process-v1-TaskDefinition"></a>

### TaskDefinition
TaskDefinition is the static/universal authoring-time description of a task.

It should remain reusable across workcells, deployments, and specific
equipment instances. Runtime-specific information such as concrete robot,
asset, station, or container bindings belongs in runtime.v1.TaskRun.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| instruction_text | [string](#string) |  | Human-readable instruction shown to the operator or author. |
| sequence_number | [int32](#int32) |  | Ordering hint within the parent sequence. |
| task_type | [TaskType](#process-v1-TaskType) |  | The semantic action to perform, e.g. FASTEN, PICK, PLACE, VERIFY. |
| target | [TaskTarget](#process-v1-TaskTarget) |  | The primary static/generic thing/location/resource this task acts on. |
| insertion_offset | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Optional static guidance/planning hint from final pose to pre-insertion pose, in mm. |
| approach_offset | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Optional static guidance/planning hint from final pose to preferred approach pose, in mm. |
| tool_requirement | [capability.v1.ToolRequirement](#capability-v1-ToolRequirement) |  | Tools or tool roles needed to perform the task. |
| skill_requirements | [capability.v1.SkillRequirement](#capability-v1-SkillRequirement) | repeated | Skills/qualifications needed by the acting human/robot. |
| validation | [ValidationRequirement](#process-v1-ValidationRequirement) |  | How task completion should be confirmed or validated. |
| execution_policy | [TaskExecutionPolicy](#process-v1-TaskExecutionPolicy) |  | Static execution policy, preferences, and permissions used by planning/runtime. |
| safety_relevance | [common.v1.SafetyRelevance](#common-v1-SafetyRelevance) |  | Safety significance of the task. |
| source | [TaskEndpoint](#process-v1-TaskEndpoint) |  | Optional static/generic source reference for move, pick/place, kitting, storage, tray, pallet, or fixture operations. |
| destination | [TaskEndpoint](#process-v1-TaskEndpoint) |  | Optional static/generic destination reference for move, pick/place, kitting, storage, tray, pallet, or fixture operations. |
| quantity | [QuantityRequirement](#process-v1-QuantityRequirement) |  | Amount of the target part or material handled by this task. Omit only when quantity is not meaningful. |
| applicability | [variance.v1.VariantCondition](#variance-v1-VariantCondition) |  | The task applies when this condition, every ancestor sequence&#39;s and the recipe&#39;s include condition hold. Empty means it applies wherever its sequence does. Its axes are axes of the recipe&#39;s product. |
| overrides | [TaskOverride](#process-v1-TaskOverride) | repeated | adjust small authoring/runtime details when the task is otherwise the same task. |
| constraints | [TaskConstraint](#process-v1-TaskConstraint) | repeated | Semantic conditions that supplement the task&#39;s validation mechanism. |






<a name="process-v1-TaskDefinitions"></a>

### TaskDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [TaskDefinition](#process-v1-TaskDefinition) | repeated |  |






<a name="process-v1-TaskEndpoint"></a>

### TaskEndpoint
TaskEndpoint is used for source/destination style references in tasks such
as pick/place, move, kitting, and transfer operations.

Like TaskTarget, TaskEndpoint is static/generic and should remain reusable
across workcells. Concrete runtime bindings belong in runtime.v1.TaskRun.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| product | [ProductTarget](#process-v1-ProductTarget) |  |  |
| container | [ContainerTarget](#process-v1-ContainerTarget) |  |  |






<a name="process-v1-TaskExecutionPolicy"></a>

### TaskExecutionPolicy



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| assignment_preference | [TaskAssignmentPreference](#process-v1-TaskAssignmentPreference) |  |  |
| actor_constraint | [capability.v1.ActorConstraint](#capability-v1-ActorConstraint) |  |  |
| can_reassign | [bool](#bool) |  |  |
| can_undo | [bool](#bool) |  |  |
| actor_unavailability_policy | [ActorUnavailabilityPolicy](#process-v1-ActorUnavailabilityPolicy) |  |  |
| estimated_human_duration | [common.v1.EstimatedDuration](#common-v1-EstimatedDuration) |  |  |
| estimated_robot_duration | [common.v1.EstimatedDuration](#common-v1-EstimatedDuration) |  |  |
| require_full_guidance | [bool](#bool) |  |  |






<a name="process-v1-TaskOverride"></a>

### TaskOverride
TaskOverride applies small variant-specific adjustments to a task that remains
semantically the same operation. Use TaskDefinition.applicability and separate
task definitions when a variant requires a materially different operation,
tool, skill, safety classification, or sequence structure.

The first override whose condition holds applies; later ones are ignored.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| when | [variance.v1.VariantCondition](#variance-v1-VariantCondition) |  |  |
| instruction_text | [string](#string) |  | Variant-specific instruction text. |
| target | [TaskTarget](#process-v1-TaskTarget) |  | Variant-specific target, e.g. a different colored part occurrence |
| insertion_offset | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Variant-specific insertion offset. |
| approach_offset | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Variant-specific approach offset. |






<a name="process-v1-TaskTarget"></a>

### TaskTarget
TaskTarget captures the static authoring-time target of a task.

It intentionally avoids concrete runtime/deployment bindings such as
specific robot instances, camera instances, or pallet instances. Those should
instead be resolved into runtime.v1.TaskRun / TaskRuntimeBinding.

---------------------------------------------------------------------------
What the task acts on
---------------------------------------------------------------------------
These fields describe the static/generic authoring intent of the task.
They should stay reusable across workcells and deployments.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| product | [ProductTarget](#process-v1-ProductTarget) |  | Optional product-structure target. |
| container | [ContainerTarget](#process-v1-ContainerTarget) |  | Optional container/slot target. |
| resource | [ResourceTarget](#process-v1-ResourceTarget) |  | Optional generic resource target. |






<a name="process-v1-ValidationRequirement"></a>

### ValidationRequirement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| require_tool_feedback | [bool](#bool) |  |  |
| require_vision_check | [bool](#bool) |  |  |
| allow_manual_confirmation | [bool](#bool) |  |  |
| manual_confirmation_min_level | [capability.v1.SkillLevel](#capability-v1-SkillLevel) |  |  |
| mode | [resources.v1.ValidationMode](#resources-v1-ValidationMode) |  |  |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated |  |








<a name="process-v1-ActorUnavailabilityPolicy"></a>

### ActorUnavailabilityPolicy


| Name | Number | Description |
| ---- | ------ | ----------- |
| ACTOR_UNAVAILABILITY_POLICY_UNSPECIFIED | 0 | Use the default policy: - for a task that has not started, attempt reassignment when can_reassign is true; - for an in-progress task, suspend it and require an explicit handover or resume decision; - if no replacement exists, mark assignment as blocked and retry after a later availability change. |
| ACTOR_UNAVAILABILITY_POLICY_WAIT_FOR_ACTOR | 1 | Retain the current assignment. If the task is in progress, suspend it until the same actor becomes available again. |
| ACTOR_UNAVAILABILITY_POLICY_REASSIGN_IF_NOT_STARTED | 2 | Automatically choose another available capable actor if the task has not started. An in-progress task is instead suspended and requires an explicit handover decision. |
| ACTOR_UNAVAILABILITY_POLICY_SUSPEND_AND_REASSIGN | 3 | For an in-progress task, suspend execution and select another available capable actor. The task remains suspended until the handover is explicitly accepted by resuming it. |



<a name="process-v1-TaskAssignmentPreference"></a>

### TaskAssignmentPreference


| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_ASSIGNMENT_PREFERENCE_UNSPECIFIED | 0 |  |
| TASK_ASSIGNMENT_PREFERENCE_PREFER_HUMAN | 1 |  |
| TASK_ASSIGNMENT_PREFERENCE_ONLY_HUMAN | 2 |  |
| TASK_ASSIGNMENT_PREFERENCE_PREFER_ROBOT | 3 |  |
| TASK_ASSIGNMENT_PREFERENCE_ONLY_ROBOT | 4 | Only use this if it truly must be done by a robot. Otherwise use prefer-robot |
| TASK_ASSIGNMENT_PREFERENCE_EITHER | 5 |  |



<a name="process-v1-TaskType"></a>

### TaskType


| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_TYPE_UNSPECIFIED | 0 |  |
| TASK_TYPE_INSPECT | 1 |  |
| TASK_TYPE_FASTEN | 2 |  |
| TASK_TYPE_UNFASTEN | 3 |  |
| TASK_TYPE_MOUNT | 4 |  |
| TASK_TYPE_UNMOUNT | 5 |  |
| TASK_TYPE_MOVE | 6 |  |
| TASK_TYPE_REMOVE | 7 |  |
| TASK_TYPE_APPLY | 8 |  |
| TASK_TYPE_WIPE | 9 |  |
| TASK_TYPE_ALIGN | 10 |  |
| TASK_TYPE_INSERT | 11 |  |
| TASK_TYPE_HOLD | 12 |  |
| TASK_TYPE_VERIFY | 13 |  |
| TASK_TYPE_PICK | 14 |  |
| TASK_TYPE_PLACE | 15 |  |
| TASK_TYPE_SCAN | 16 |  |
| TASK_TYPE_WAIT | 17 |  |
| TASK_TYPE_CHECK | 18 |  |
| TASK_TYPE_ACKNOWLEDGE | 19 | Start, stop, reset, open, close, |










<a name="process_v1_process_recipe-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## process/v1/process_recipe.proto



<a name="process-v1-AddChildSequenceRequest"></a>

### AddChildSequenceRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe_id | [string](#string) |  |  |
| sequence_id | [string](#string) |  |  |
| recipe_revision | [uint64](#uint64) | optional | The revision of the recipe the request is based on. When set, the backend refuses the request if the recipe has another revision, i.e. if its tree changed since (cobotar/protocol#30). |






<a name="process-v1-AddChildTaskRequest"></a>

### AddChildTaskRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe_id | [string](#string) |  |  |
| sequence_id | [string](#string) |  |  |
| recipe_revision | [uint64](#uint64) | optional | The revision of the recipe the request is based on. When set, the backend refuses the request if the recipe has another revision, i.e. if its tree changed since (cobotar/protocol#30). |






<a name="process-v1-AddRootSequenceRequest"></a>

### AddRootSequenceRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe_id | [string](#string) |  |  |
| recipe_revision | [uint64](#uint64) | optional | The revision of the recipe the request is based on. When set, the backend refuses the request if the recipe has another revision, i.e. if its tree changed since (cobotar/protocol#30). |






<a name="process-v1-CreateProcessRecipe"></a>

### CreateProcessRecipe



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe | [ProcessRecipe](#process-v1-ProcessRecipe) |  |  |
| sequences | [SequenceDefinition](#process-v1-SequenceDefinition) | repeated |  |
| tasks | [TaskDefinition](#process-v1-TaskDefinition) | repeated |  |






<a name="process-v1-MoveTaskRequest"></a>

### MoveTaskRequest
MoveTaskRequest moves an existing task from the sequence that currently
lists it in child_task_ids to destination_sequence_id. The backend applies
both sequence updates and the optional task edit atomically, and validates
the resulting recipe tree before committing it.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe_id | [string](#string) |  |  |
| task_id | [string](#string) |  |  |
| destination_sequence_id | [string](#string) |  |  |
| recipe_revision | [uint64](#uint64) | optional | The revision of the recipe the request is based on. When set, the backend refuses the request if the recipe has another revision, i.e. if its tree changed since (cobotar/protocol#30). |
| task | [TaskDefinition](#process-v1-TaskDefinition) |  | The task as it should be stored after the move. Omit it to preserve the existing task definition. When present, its id must equal task_id. |






<a name="process-v1-ProcessRecipe"></a>

### ProcessRecipe
ProcessRecipe describes the following:
- What work must be done
- What kinds of capabilities are required
- What tool roles are required
- What skills are required
- What actor constrains exist
- What validation is needed

Its sequences and tasks form a tree under root_sequence_id, along which
their poses resolve from the process-run origin (cobotar/protocol#50, see
SequenceDefinition.local_target). The backend checks the tree, with the
`process_pose.*` rule IDs listed there, before it accepts a change.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [ProcessType](#process-v1-ProcessType) |  |  |
| product_definition_id | [string](#string) |  |  |
| applicability | [RecipeApplicability](#process-v1-RecipeApplicability) |  | Requires product_definition_id when it has conditions. |
| root_sequence_id | [string](#string) |  |  |
| sequence_ids | [string](#string) | repeated |  |
| task_ids | [string](#string) | repeated |  |
| supported_container_definition_ids | [string](#string) | repeated | Containers (typically fixture/pallet definitions) that this recipe is intended to run with. |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| revision | [uint64](#uint64) |  | Revision of the recipe&#39;s whole tree, set by the backend: it increases with every change to the recipe or to one of its sequence or task definitions, which carry no revision of their own (cobotar/protocol#19). Revisions are immutable: a recipe tree at a given (id, revision) never changes, so clients may cache it. An update has to carry the revision of the recipe it was based on, and is refused if the recipe changed since. So do updates of its sequences and tasks (UpdateSequenceDefinition, UpdateTaskDefinition) and, optionally, the tree requests (cobotar/protocol#30). Ignored on create. |






<a name="process-v1-ProcessRecipes"></a>

### ProcessRecipes



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ProcessRecipe](#process-v1-ProcessRecipe) | repeated |  |






<a name="process-v1-RecipeApplicability"></a>

### RecipeApplicability
RecipeApplicability says for which configurations of the recipe&#39;s product the
recipe applies. Its conditions, and those of the recipe&#39;s sequences, tasks
and task overrides, name axes and options of that product
(cobotar/protocol#9); the backend checks this when the recipe is saved. A
recipe without a product, e.g. a checklist or a startup procedure, has no
conditions; one that needs them names a product, which can be a placeholder
or the machine itself.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| include | [variance.v1.VariantCondition](#variance-v1-VariantCondition) |  | The recipe applies when this condition holds, and it&#39;s inherited by every sequence and task of the recipe. Empty means every configuration. |
| exclude | [variance.v1.VariantCondition](#variance-v1-VariantCondition) | repeated | The recipe is rejected when any of these conditions holds. |






<a name="process-v1-RemoveSequenceRequest"></a>

### RemoveSequenceRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe_id | [string](#string) |  |  |
| sequence_id | [string](#string) |  |  |
| try_keep_children | [bool](#bool) |  | If true, all children are assign to the parent of the sequence - if the sequence have a parent |
| recipe_revision | [uint64](#uint64) | optional | The revision of the recipe the request is based on. When set, the backend refuses the request if the recipe has another revision, i.e. if its tree changed since (cobotar/protocol#30). |






<a name="process-v1-RemoveTaskRequest"></a>

### RemoveTaskRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe_id | [string](#string) |  |  |
| task_id | [string](#string) |  |  |
| recipe_revision | [uint64](#uint64) | optional | The revision of the recipe the request is based on. When set, the backend refuses the request if the recipe has another revision, i.e. if its tree changed since (cobotar/protocol#30). |






<a name="process-v1-UpdateSequenceDefinition"></a>

### UpdateSequenceDefinition
UpdateSequenceDefinition updates a sequence definition
(edit.sequence_definition.update). A sequence carries no revision of its own,
so the update carries the revision of the recipe that contains it, as the
client loaded the sequence: the backend refuses it if the recipe has another
revision, i.e. if its tree changed since (cobotar/protocol#30). For a
sequence no recipe contains, recipe_revision is ignored.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| sequence | [SequenceDefinition](#process-v1-SequenceDefinition) |  |  |
| recipe_revision | [uint64](#uint64) |  |  |






<a name="process-v1-UpdateTaskDefinition"></a>

### UpdateTaskDefinition
UpdateTaskDefinition updates a task definition (edit.task_definition.update).
A task carries no revision of its own, so the update carries the revision of
the recipe that contains it, as the client loaded the task: the backend
refuses it if the recipe has another revision, i.e. if its tree changed since
(cobotar/protocol#30). For a task no recipe contains, recipe_revision is
ignored.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| task | [TaskDefinition](#process-v1-TaskDefinition) |  |  |
| recipe_revision | [uint64](#uint64) |  |  |








<a name="process-v1-ProcessType"></a>

### ProcessType


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_TYPE_UNSPECIFIED | 0 |  |
| PROCESS_TYPE_ASSEMBLY | 1 | Example: build gearbox |
| PROCESS_TYPE_DISASSEMBLY | 2 | Example: take mould apart for maintenance |
| PROCESS_TYPE_INSPECTION | 3 | Example: QC Check |
| PROCESS_TYPE_CHECKLIST | 4 | Example: line startup |
| PROCESS_TYPE_KITTING | 5 | Example: prepare parts kit |
| PROCESS_TYPE_MAINTENANCE | 6 | Example: replace filter |










<a name="variance_v1_variant_configuration-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## variance/v1/variant_configuration.proto



<a name="variance-v1-NamedVariantChoice"></a>

### NamedVariantChoice
NamedVariantChoice is a named configuration with the operator&#39;s choices for
the product&#39;s select-at-load groups (VariantGroup.select_at_load,
cobotar/protocol#35), e.g. &#34;Phone2Lite&#34; with the case in blue.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| named_variant_configuration_id | [string](#string) |  | One of the product&#39;s named configurations, by ID. |
| select_at_load | [VariantConfiguration](#variance-v1-VariantConfiguration) |  | The selected axes of the select-at-load groups, and nothing else. A product without such groups is loaded with the named configuration alone. |






<a name="variance-v1-NamedVariantConfiguration"></a>

### NamedVariantConfiguration
NamedVariantConfiguration is a configuration a product names, e.g. a row of
the configuration table (&#34;Full spec, black&#34;), which an operator can pick
instead of choosing axis by axis. It holds the selected axes only, apart from
those of select-at-load groups (VariantGroup.select_at_load), which are
chosen when a process is loaded. Named configurations are shortcuts: they
don&#39;t define which configurations are valid.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| configuration | [VariantConfiguration](#variance-v1-VariantConfiguration) |  |  |






<a name="variance-v1-VariantConfiguration"></a>

### VariantConfiguration
VariantConfiguration selects one option per axis. In requests (loads and
recipe generation) it holds the selected axes only: the backend adds the
derived axes (VariantAxis.derivation) and refuses an incomplete, excluded
or ambiguous configuration. On a process run it holds every axis, derived
ones included.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| selections | [VariantSelection](#variance-v1-VariantSelection) | repeated |  |






<a name="variance-v1-VariantSelection"></a>

### VariantSelection



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| axis_id | [string](#string) |  | &#34;hinge_side&#34; |
| option_id | [string](#string) |  | &#34;left&#34; |















<a name="process_v1_generation_requests-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## process/v1/generation_requests.proto



<a name="process-v1-DraftDisassemblyProcessRecipeGenerateRequest"></a>

### DraftDisassemblyProcessRecipeGenerateRequest
DraftDisassemblyProcessRecipeGenerateRequest asks the backend to generate a
draft ProcessRecipe of type DISASSEMBLY from a ProductDefinition plus
generation options.

This is intended for authoring-time generation, not runtime execution.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| product_definition_id | [string](#string) |  | The product structure that should be transformed into a draft recipe. |
| recipe_id | [string](#string) |  | Optional explicit recipe id for the generated recipe. If empty, the generator/backend may assign one. |
| recipe_name | [string](#string) |  | Human-readable name for the generated recipe. |
| recipe_icon | [string](#string) |  | Optional icon for the generated recipe. |
| recipe_description | [string](#string) |  | Optional human-readable description for the generated recipe. |
| variant_generation_mode | [VariantGenerationMode](#process-v1-VariantGenerationMode) |  |  |
| variant_configuration | [variance.v1.VariantConfiguration](#variance-v1-VariantConfiguration) |  | Required when variant_generation_mode is SELECTED_CONFIGURATION. Holds the selected axes only; the backend adds the derived ones and refuses an invalid configuration, as for process loads. |
| insert_hold_before_unfasten_group | [bool](#bool) |  | If true, the generator may insert HOLD tasks before grouped UNFASTEN work when that improves stability and task flow during disassembly. |
| group_fasteners_threshold | [int32](#int32) |  | Minimum number of sibling fasteners required before grouping them into a shared fastener-removal-oriented sequence. |
| group_repeated_parts_threshold | [int32](#int32) |  | Minimum number of repeated sibling parts required before grouping them into a shared repeated-parts disassembly sequence. |
| generate_verify_tasks | [bool](#bool) |  | If true, the generator may insert VERIFY tasks where appropriate, for example to confirm that a part, fastener, or material has been removed. |
| prefer_move_tasks_when_possible | [bool](#bool) |  | If true, the generator may prefer MOVE tasks when the operation can be reasonably interpreted as repositioning rather than removal. TODO: prefer_move_tasks_when_possible may be unnecessary if staging should follow removal rather than replace it. In that case, something like generate_staging_tasks would be clearer. |
| include_optional_nodes | [bool](#bool) |  | If true, nodes marked as optional will be included. |
| generate_wipe_tasks | [bool](#bool) |  | If true, the generator may insert WIPE tasks where appropriate. TODO: A disassembly-specific wiping hint may eventually be needed; requires_wiping is currently direction-neutral. |
| target_container_definition_ids | [string](#string) | repeated | Container definitions that removed parts, fasteners, or subassemblies may be staged into during disassembly. These can be fixtures, trays, kits, or storage containers depending on the intended workflow. TODO: target_container_definition_ids cannot map individual parts to containers or slots. With one target, it is applied automatically; with multiple targets, they remain recipe-level candidates. A per-node disposition/destination mapping would help. |
| root_node_id | [string](#string) |  | Optional disassembly scope. If empty, the generator may consider the full product structure. If set, generation should focus on the specified assembly node and its relevant disassembly paths/subtrees. |
| preserve_subassemblies_when_possible | [bool](#bool) |  | If true, the generator should prefer removing subassemblies as intact units when feasible instead of always decomposing them into all child parts. |
| reverse_child_sequence_order | [bool](#bool) |  | If true, the generator may prefer reversing child ordering hints from the product structure when deriving disassembly sequences. |
| generate_inspect_tasks | [bool](#bool) |  | If true, the generator may insert INSPECT tasks where appropriate, for example to assess wear, damage, residue, or part condition after removal. |






<a name="process-v1-DraftProcessRecipeGenerateIssue"></a>

### DraftProcessRecipeGenerateIssue
DraftProcessRecipeGenerateIssue describes a non-fatal issue or warning
encountered during recipe generation.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| message | [string](#string) |  |  |
| node_id | [string](#string) |  |  |
| part_definition_id | [string](#string) |  |  |






<a name="process-v1-DraftProcessRecipeGenerateRequest"></a>

### DraftProcessRecipeGenerateRequest
DraftProcessRecipeGenerateRequest asks the backend to generate a draft
ProcessRecipe from a ProductDefinition plus generation options.

This is intended for authoring-time generation, not runtime execution.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| product_definition_id | [string](#string) |  | The product structure that should be transformed into a draft recipe. |
| recipe_id | [string](#string) |  | Optional explicit recipe id for the generated recipe. If empty, the generator/backend may assign one. |
| recipe_name | [string](#string) |  | Human-readable name for the generated recipe. |
| recipe_icon | [string](#string) |  | Optional icon for the generated recipe. |
| recipe_description | [string](#string) |  | Optional human-readable description for the generated recipe. |
| variant_generation_mode | [VariantGenerationMode](#process-v1-VariantGenerationMode) |  |  |
| variant_configuration | [variance.v1.VariantConfiguration](#variance-v1-VariantConfiguration) |  | Required when variant_generation_mode is SELECTED_CONFIGURATION. Holds the selected axes only; the backend adds the derived ones and refuses an invalid configuration, as for process loads. |
| insert_align_before_fasten_group | [bool](#bool) |  | If true, the generator may insert ALIGN tasks before grouped fastener work when that improves the generated task flow. |
| group_fasteners_threshold | [int32](#int32) |  | Minimum number of sibling fasteners required before grouping them into a shared fastener-oriented sequence. |
| group_repeated_parts_threshold | [int32](#int32) |  | Minimum number of repeated sibling parts required before grouping them into a shared repeated-parts sequence. |
| generate_verify_tasks | [bool](#bool) |  | If true, the generator may insert VERIFY tasks where appropriate. |
| prefer_move_tasks_when_possible | [bool](#bool) |  | If true, the generator may prefer MOVE tasks when the operation can be reasonably interpreted as repositioning rather than installation. |
| include_optional_nodes | [bool](#bool) |  | If true, nodes marked as optional will be included. |
| generate_apply_tasks | [bool](#bool) |  | If true, the generator may insert APPLY tasks where appropriate. |
| root_node_id | [string](#string) |  | Optional assembly scope. If empty, the generator may consider the full product structure. If set, generation should focus on the specified assembly node and its relevant assembly paths/subtrees. |
| assemble_subassemblies_as_units_when_possible | [bool](#bool) |  | If true, the generator should prefer assembling subassemblies as intact units when feasible instead of always expanding them into all child parts. |
| generate_inspect_tasks | [bool](#bool) |  | If true, the generator may insert INSPECT tasks where appropriate, for example to assess fit, alignment, damage, or assembly condition. |
| source_container_definition_ids | [string](#string) | repeated | Container definitions that may act as sources for parts during assembly, for example trays, kits, or storage containers. |
| target_container_definition_ids | [string](#string) | repeated | Container definitions that may act as targets/workholding during assembly, for example fixtures or pallets used to hold the product being assembled. |






<a name="process-v1-DraftProcessRecipeGenerateResult"></a>

### DraftProcessRecipeGenerateResult
DraftProcessRecipeGenerateResult contains the generated draft recipe.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| recipe | [ProcessRecipe](#process-v1-ProcessRecipe) |  |  |
| sequences | [SequenceDefinition](#process-v1-SequenceDefinition) | repeated |  |
| tasks | [TaskDefinition](#process-v1-TaskDefinition) | repeated |  |
| issues | [DraftProcessRecipeGenerateIssue](#process-v1-DraftProcessRecipeGenerateIssue) | repeated |  |








<a name="process-v1-VariantGenerationMode"></a>

### VariantGenerationMode


| Name | Number | Description |
| ---- | ------ | ----------- |
| VARIANT_GENERATION_MODE_UNSPECIFIED | 0 |  |
| VARIANT_GENERATION_MODE_ALL_VARIANTS | 1 | Generate one recipe containing every potentially applicable node. Variant-dependent sequences and tasks keep their nodes&#39; conditions. |
| VARIANT_GENERATION_MODE_SELECTED_CONFIGURATION | 2 | Generate a recipe specialized for one concrete variant configuration. |










<a name="product_v1_part_family-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/part_family.proto



<a name="product-v1-PartFamilies"></a>

### PartFamilies



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [PartFamily](#product-v1-PartFamily) | repeated |  |






<a name="product-v1-PartFamily"></a>

### PartFamily
PartFamily links part definitions that belong together
(cobotar/protocol#36). A part joins a family with a PartFamilyMembership in
PartDefinition.families, which gives its value for every dimension of the
family. A part belongs to at most one family of each kind. A family is
global, like a part, so its members can be used in several products.

Changes, enforced by the backend:
- kind can&#39;t change after the family is created;
- while the family has members (parts whose current revision names it),
  dimensions can be renamed and reordered, but none can be added or removed
  and no key can change, since every member gives a value for exactly the
  family&#39;s dimensions;
- a family can&#39;t be removed while a part&#39;s current revision or a container
  slot names it. Earlier part revisions, kept for the runs that use them
  (cobotar/protocol#19), keep their memberships as they were, and may name a
  family that has since been removed: clients show them without it.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| kind | [PartFamilyKind](#product-v1-PartFamilyKind) |  |  |
| dimensions | [PartFamilyDimension](#product-v1-PartFamilyDimension) | repeated | How the members differ, e.g. colour and material. These are the family&#39;s own, not variant axes, since axes belong to one product and a family doesn&#39;t. |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| revision | [uint64](#uint64) |  | Revision of the part family, set by the backend: it increases with every change. An update has to carry the revision it was based on, and is refused if the family changed since. Ignored on create. |






<a name="product-v1-PartFamilyDimension"></a>

### PartFamilyDimension
PartFamilyDimension is one way the members of a part family differ, e.g.
the colour. Members give their value by key, so the name can be changed
without touching them.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  | Stable identifier within the family, e.g. &#34;colour&#34;. It can&#39;t change while the family has members. |
| name | [string](#string) |  | Display name, e.g. &#34;Colour&#34;; can be changed at any time. |






<a name="product-v1-PartFamilyMembership"></a>

### PartFamilyMembership
PartFamilyMembership says that a part belongs to a part family, and how it
differs from the other members: its value for each dimension of the family,
by dimension key, e.g. {&#34;colour&#34;: &#34;Alu-red&#34;}. The backend refuses a
membership that misses a dimension or names a key the family doesn&#39;t have,
and two members of a variant alternative family with the same values
(compared ignoring case and surrounding whitespace).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| family_id | [string](#string) |  |  |
| values | [PartFamilyMembership.ValuesEntry](#product-v1-PartFamilyMembership-ValuesEntry) | repeated |  |






<a name="product-v1-PartFamilyMembership-ValuesEntry"></a>

### PartFamilyMembership.ValuesEntry



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [string](#string) |  |  |








<a name="product-v1-PartFamilyKind"></a>

### PartFamilyKind
PartFamilyKind says how the members of a part family relate
(cobotar/protocol#36). It&#39;s fixed when the family is created.

| Name | Number | Description |
| ---- | ------ | ----------- |
| PART_FAMILY_KIND_UNSPECIFIED | 0 |  |
| PART_FAMILY_KIND_VARIANT_ALTERNATIVE | 1 | The members are the same design in another colour, material or similar, e.g. the options of a disjoint variant axis (&#34;Case – Alu-red&#34;, &#34;Case – Alu-blue&#34;). The product&#39;s variant configuration picks one, so they aren&#39;t interchangeable within a process run: a slot or kitting override that names the family accepts every member, and the configuration decides which one a run needs. A variant family has at least one dimension, and no two of its members have the same values. |
| PART_FAMILY_KIND_SUBSTITUTE | 2 | Any member will do, e.g. the same screw from two suppliers. Reserved for runtime substitution, which isn&#39;t specified yet: until then, clients and the backend treat a substitute family like any other grouping and don&#39;t swap one member for another. |










<a name="product_v1_part_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/part_definition.proto



<a name="product-v1-Dimensions"></a>

### Dimensions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| x_mm | [double](#double) |  |  |
| y_mm | [double](#double) |  |  |
| z_mm | [double](#double) |  |  |






<a name="product-v1-MaterialSpec"></a>

### MaterialSpec
MaterialSpec is meant to capture the engineering material identity of a part.
name → the material family / type
grade → the standardized grade or specification
Examples:
name: aluminium, grade: 6061-T6
name: Steel, grade: S355JR
name: stainless steel, grade: AISI 304
name: ABS, grade: general purpose
name: Polycarbonate, grade: PC-110
name: Nylon, grade: PA6 GF15
name: TPU, grade: 70 Shore A


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| category | [MaterialCategory](#product-v1-MaterialCategory) |  | Broad material class, e.g. metal, polymer, elastomer |
| name | [string](#string) |  | Material family, e.g. aluminium, steel, ABS, FR-4, epoxy adhesive |
| grade | [string](#string) |  | Standard/specification, e.g. 6061-T6, S355JR, AISI 304 |






<a name="product-v1-PartDefinition"></a>

### PartDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [PartType](#product-v1-PartType) |  | Broad functional/BOM classification of the part |
| subtype | [string](#string) |  | Optional finer-grained classification, e.g. led, resistor, battery, circuit_breaker, wire_harness, grease |
| weight_g | [int64](#int64) |  | weight in grams |
| dimensions | [Dimensions](#product-v1-Dimensions) |  |  |
| material | [MaterialSpec](#product-v1-MaterialSpec) |  |  |
| default_model_id | [string](#string) |  | Can later be extended to: CAD model (STEP), AR model (FBX), and lightweight mesh (OBJ) |
| handling | [PartHandlingProfile](#product-v1-PartHandlingProfile) |  |  |
| process | [PartProcessProfile](#product-v1-PartProcessProfile) |  |  |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| version | [string](#string) |  |  |
| revision | [uint64](#uint64) |  | Revision of the part definition, set by the backend: it increases with every change (cobotar/protocol#19). It isn&#39;t the user-facing version. Revisions are immutable: a part definition at a given (id, revision) never changes, so clients may cache it. An update has to carry the revision of the part definition it was based on, and is refused if it changed since. Ignored on create. |
| families | [PartFamilyMembership](#product-v1-PartFamilyMembership) | repeated | The part families this part belongs to, with its value for each of their dimensions (cobotar/protocol#36), e.g. the variant family of a case in several colours. At most one family of each kind; the backend refuses unknown families and a second family of a kind. An imported part names its families by key instead (ImportedPart.families). |






<a name="product-v1-PartDefinitions"></a>

### PartDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [PartDefinition](#product-v1-PartDefinition) | repeated |  |






<a name="product-v1-PartHandlingProfile"></a>

### PartHandlingProfile
PartHandlingProfile captures physical handling constraints that follow the
part regardless of the process it appears in.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| fragile | [bool](#bool) |  | Part can be damaged by drops, shocks, bending, crushing, or rough handling. |
| esd_sensitive | [bool](#bool) |  | Part requires electrostatic discharge precautions during handling. |
| requires_two_hand_lift | [bool](#bool) |  | Part is heavy or awkward, but can still be lifted manually by an operator. |
| requires_lifting_assistance | [bool](#bool) |  | Part is heavier than what an operator is allowed or expected to lift manually. |
| requires_fixture_support | [bool](#bool) |  | Part cannot realistically be handled or assembled without fixture support. |
| default_grip_force_n | [double](#double) |  | Default gripping/clamping force that should be applied to grip the part. |
| max_grip_force_n | [double](#double) |  | Maximum gripping/clamping force that may be applied without damaging the part. |
| default_torque_nm | [double](#double) |  | Default torque that should be applied to the part or its fastening interface. |
| max_torque_nm | [double](#double) |  | Maximum torque that may be applied to the part or its fastening interface. |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated | Additional handling constraints not represented by dedicated fields. |






<a name="product-v1-PartProcessProfile"></a>

### PartProcessProfile
PartProcessProfile captures defaults and hints used when generating processes
involving this part.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| estimated_human_duration | [common.v1.EstimatedDuration](#common-v1-EstimatedDuration) |  | Default duration estimate for tasks performed by a human. |
| estimated_robot_duration | [common.v1.EstimatedDuration](#common-v1-EstimatedDuration) |  | Default duration estimate for tasks performed by a robot. |
| require_full_guidance | [bool](#bool) |  | Generated tasks should default to full step-by-step guidance for this part. |
| inspect_before_assemble | [bool](#bool) |  | Generate or recommend inspection before this part is assembled. |
| inspect_after_disassemble | [bool](#bool) |  | Generate or recommend inspection after this part is disassembled. |
| pre_lubrication_part_id | [string](#string) |  | Consumable part to apply before inserting or assembling this part, e.g. grease or lubricant. |
| post_lubrication_part_id | [string](#string) |  | Consumable part to apply after inserting or assembling this part, e.g. sealant or finishing lubricant. |
| requires_wiping | [bool](#bool) |  | Generate or recommend wiping/cleaning tasks for this part. |
| constraints | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated | Additional process-generation constraints not represented by dedicated fields. |








<a name="product-v1-MaterialCategory"></a>

### MaterialCategory


| Name | Number | Description |
| ---- | ------ | ----------- |
| MATERIAL_CATEGORY_UNSPECIFIED | 0 |  |
| MATERIAL_CATEGORY_METAL | 1 | Metals and metal alloys |
| MATERIAL_CATEGORY_POLYMER | 2 | Thermoplastics / thermosets |
| MATERIAL_CATEGORY_ELASTOMER | 3 | Flexible rubber-like materials |
| MATERIAL_CATEGORY_COMPOSITE | 4 | Fiber-reinforced / layered materials |
| MATERIAL_CATEGORY_CERAMIC | 5 | Ceramics and similar brittle inorganic materials |
| MATERIAL_CATEGORY_GLASS | 6 | Glass and glass-like transparent materials |
| MATERIAL_CATEGORY_WOOD | 7 | Wood and wood-derived materials |
| MATERIAL_CATEGORY_FOAM | 8 | Cellular / expanded materials |
| MATERIAL_CATEGORY_ELECTRONICS_SUBSTRATE | 9 | PCB substrate materials such as FR-4, polyimide, CEM-1, ceramic PCB |
| MATERIAL_CATEGORY_CHEMICAL | 10 | Adhesive, grease, sealant, potting compound, coating, flux, etc. |
| MATERIAL_CATEGORY_OTHER | 99 | Anything not fitting the categories above |



<a name="product-v1-PartType"></a>

### PartType


| Name | Number | Description |
| ---- | ------ | ----------- |
| PART_TYPE_UNSPECIFIED | 0 |  |
| PART_TYPE_COMPONENT | 1 | General mechanical or non-specialized part/component |
| PART_TYPE_FASTENER | 2 | Screw, bolt, nut, washer, rivet, insert, clip, etc. |
| PART_TYPE_CONSUMABLE | 4 | General consumable used up during assembly or maintenance |
| PART_TYPE_LABEL | 5 | Sticker, rating plate, barcode label, warning label, etc. |
| PART_TYPE_PACKAGING | 6 | Box, bag, foam insert, tray cover, spacer, etc. |
| PART_TYPE_PCB | 7 | Bare or populated printed circuit board |
| PART_TYPE_ELECTRONIC_COMPONENT | 8 | LED, resistor, capacitor, IC, connector, relay, fuse, etc. |
| PART_TYPE_ELECTRICAL_COMPONENT | 9 | Breaker, terminal block, battery, switch, power supply, wire harness, etc. |
| PART_TYPE_CABLE | 10 | Wire, cable, wire set, cable assembly, harness |
| PART_TYPE_DISPENSED_MATERIAL | 11 | Grease, glue, sealant, potting compound, solder paste, flux, etc. |
| PART_TYPE_FINAL_PRODUCT | 20 | A part that is itself composed of multiple child parts, which together form a product |
| PART_TYPE_SUBASSEMBLY | 21 | A part that is itself composed of multiple child parts, |










<a name="process_v1_kitting_generation-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## process/v1/kitting_generation.proto



<a name="process-v1-DraftKittingProcessRecipeGenerateRequest"></a>

### DraftKittingProcessRecipeGenerateRequest
DraftKittingProcessRecipeGenerateRequest asks the backend to generate an
authoring-time draft ProcessRecipe of type KITTING from a ProductDefinition.

The resulting recipe contains static definition-level routing. Concrete
inventory and container instances are resolved when creating a ProcessRun.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| product_definition_id | [string](#string) |  | Product structure whose applicable BOM items should be kitted. |
| recipe_id | [string](#string) |  | Optional explicit ID for the generated recipe. If empty, the backend assigns a deterministic or generated ID. |
| recipe_name | [string](#string) |  | Optional human-readable name. The backend derives one if empty. |
| recipe_icon | [string](#string) |  | Optional icon. The backend supplies a default if empty. |
| recipe_description | [string](#string) |  | Optional human-readable description. |
| variant_generation_mode | [VariantGenerationMode](#process-v1-VariantGenerationMode) |  |  |
| variant_configuration | [variance.v1.VariantConfiguration](#variance-v1-VariantConfiguration) |  | Required when variant_generation_mode is SELECTED_CONFIGURATION. Holds the selected axes only; the backend adds the derived ones and refuses an invalid configuration, as for process loads. |
| root_node_id | [string](#string) |  | Optional subtree to kit. If empty, generation starts at the product root. |
| include_optional_nodes | [bool](#bool) |  | Include applicable nodes marked optional. |
| bom_mode | [KittingBomMode](#process-v1-KittingBomMode) |  | Determines whether subassemblies are expanded or supplied as kit items. |
| product_units_per_kit | [uint32](#uint32) | optional | Number of product units served by one completed kit. Defaults to one. This is not the number of kits to execute; execution batching belongs to ProcessRun creation. |
| source_container_definition_ids | [string](#string) | repeated | Candidate source container definitions. Slots supporting each part are selected automatically unless overridden by routing_overrides. |
| target_kit_container_definition_id | [string](#string) |  | Destination kit container definition. Must reference a ContainerDefinition with type CONTAINER_TYPE_KIT. Automatic routing uses its KIT_SLOT definitions. Its KIT_SLOT definitions are matched to applicable parts. If empty, the backend may emit generic destinations and report generation issues. |
| routing_overrides | [KittingItemRoutingOverride](#process-v1-KittingItemRoutingOverride) | repeated | Per-occurrence or per-part selection and routing overrides. |
| item_order | [KittingItemOrder](#process-v1-KittingItemOrder) |  | Ordering between independently kittable item sequences. |
| item_validation_mode | [KittingItemValidationMode](#process-v1-KittingItemValidationMode) |  | Validation generated for each transferred item. |
| generate_final_kit_verification | [bool](#bool) |  | Generate a final VERIFY task confirming overall kit completeness. |
| unresolved_item_policy | [UnresolvedKittingItemPolicy](#process-v1-UnresolvedKittingItemPolicy) |  | Behavior when an item cannot be assigned a suitable source or kit slot. |
| excluded_part_types | [product.v1.PartType](#product-v1-PartType) | repeated | Part classifications to omit after variant and BOM expansion. |
| aggregation_mode | [KittingAggregationMode](#process-v1-KittingAggregationMode) |  | Controls aggregation of repeated occurrences into quantity-bearing tasks. |
| task_granularity | [KittingTaskGranularity](#process-v1-KittingTaskGranularity) |  | Controls atomic MOVE versus explicit PICK and PLACE task generation. |






<a name="process-v1-KittingItemRoutingOverride"></a>

### KittingItemRoutingOverride
Overrides selection or static routing for one product occurrence, every
occurrence of a particular part definition, or every occurrence of a part in
a part family.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| assembly_node_id | [string](#string) |  | Select one exact occurrence from the ProductDefinition assembly tree. |
| part_definition_id | [string](#string) |  | Select every applicable occurrence referencing this PartDefinition. |
| action | [KittingItemAction](#process-v1-KittingItemAction) |  | Optionally force inclusion or exclusion. UNSPECIFIED only overrides routing. |
| source | [ContainerTarget](#process-v1-ContainerTarget) |  | Optional authoring-time source constraint. References a container definition and optionally one of its storage slots—not a runtime instance. |
| destination | [ContainerTarget](#process-v1-ContainerTarget) |  | Optional authoring-time destination constraint. References the target kit definition and optionally a particular kit slot. |
| part_family_id | [string](#string) |  | Select every applicable occurrence of a part in this part family (product.v1.PartFamily, cobotar/protocol#36), e.g. the case in every colour. An override for an occurrence or a part applies before one for its family. |








<a name="process-v1-KittingAggregationMode"></a>

### KittingAggregationMode
Controls whether repeated occurrences are emitted individually or combined
into a quantity-bearing transfer.

| Name | Number | Description |
| ---- | ------ | ----------- |
| KITTING_AGGREGATION_MODE_UNSPECIFIED | 0 | Backend default. Recommended default: BY_PART_AND_ROUTE. |
| KITTING_AGGREGATION_MODE_PER_OCCURRENCE | 1 | Generate one item sequence for every applicable assembly-node occurrence. |
| KITTING_AGGREGATION_MODE_BY_PART_AND_ROUTE | 2 | Combine occurrences only when their part definition, source and destination are identical. This avoids merging parts routed to different kit slots. |



<a name="process-v1-KittingBomMode"></a>

### KittingBomMode
Controls whether kitting expands subassemblies into their constituent parts
or treats each subassembly occurrence as one supplied kit item.

| Name | Number | Description |
| ---- | ------ | ----------- |
| KITTING_BOM_MODE_UNSPECIFIED | 0 | Backend default. Recommended default: LEAF_PARTS. |
| KITTING_BOM_MODE_LEAF_PARTS | 1 | Recursively expand subassemblies and kit their leaf-part occurrences. |
| KITTING_BOM_MODE_SUBASSEMBLIES_AS_ITEMS | 2 | Treat applicable subassembly occurrences as individual kit items and do not include their descendants. |



<a name="process-v1-KittingItemAction"></a>

### KittingItemAction
Controls final inclusion of an item that was selected by the normal
variant, root, BOM, optional-node, and part-type filters.

| Name | Number | Description |
| ---- | ------ | ----------- |
| KITTING_ITEM_ACTION_UNSPECIFIED | 0 | Do not change final inclusion. The override may still provide routing. |
| KITTING_ITEM_ACTION_INCLUDE | 1 | Keep the normally selected item included.

This is primarily useful on an occurrence override to counter a broader part-definition EXCLUDE. It does not override normal variant, root, BOM, optional-node, or excluded-part-type filtering. |
| KITTING_ITEM_ACTION_EXCLUDE | 2 | Omit the normally selected item.

This applies only to generated kit-item candidates and does not prune descendants of structural groups or expanded subassemblies. |



<a name="process-v1-KittingItemOrder"></a>

### KittingItemOrder
Controls ordering between independently kittable items. The PICK and PLACE
steps belonging to one item remain ordered regardless of this setting.

| Name | Number | Description |
| ---- | ------ | ----------- |
| KITTING_ITEM_ORDER_UNSPECIFIED | 0 | Backend default. Recommended default: ANY_ORDER. |
| KITTING_ITEM_ORDER_ANY_ORDER | 1 | Item sequences may execute in any order. This allows runtime selection based on availability, proximity, or operator preference. |
| KITTING_ITEM_ORDER_PRODUCT_SEQUENCE | 2 | Follow sequence hints from the ProductDefinition. |
| KITTING_ITEM_ORDER_TARGET_SLOT_SEQUENCE | 3 | Follow the ordering of destination slots in the target kit definition. |



<a name="process-v1-KittingItemValidationMode"></a>

### KittingItemValidationMode
Controls how each transferred item is validated.

| Name | Number | Description |
| ---- | ------ | ----------- |
| KITTING_ITEM_VALIDATION_MODE_UNSPECIFIED | 0 | Backend default. Recommended default: MANUAL. |
| KITTING_ITEM_VALIDATION_MODE_NONE | 1 | Do not generate item-level validation. |
| KITTING_ITEM_VALIDATION_MODE_MANUAL | 2 | Require manual confirmation that the correct item was transferred. |
| KITTING_ITEM_VALIDATION_MODE_SCAN | 3 | Generate a SCAN task to identify or verify the transferred item. |
| KITTING_ITEM_VALIDATION_MODE_VISION | 4 | Require a vision/presence check for the transferred item. |



<a name="process-v1-KittingTaskGranularity"></a>

### KittingTaskGranularity
Controls whether a transfer is represented as one atomic task or as explicit
PICK and PLACE tasks.

| Name | Number | Description |
| ---- | ------ | ----------- |
| KITTING_TASK_GRANULARITY_UNSPECIFIED | 0 | Backend default. Recommended default: ATOMIC_TRANSFER. |
| KITTING_TASK_GRANULARITY_ATOMIC_TRANSFER | 1 | Generate one MOVE task carrying source, destination and quantity. |
| KITTING_TASK_GRANULARITY_PICK_AND_PLACE | 2 | Generate an ordered PICK followed by PLACE for every item or aggregation. |



<a name="process-v1-UnresolvedKittingItemPolicy"></a>

### UnresolvedKittingItemPolicy
Controls how generation handles an item whose source or destination cannot
be resolved from container definitions and routing overrides.

| Name | Number | Description |
| ---- | ------ | ----------- |
| UNRESOLVED_KITTING_ITEM_POLICY_UNSPECIFIED | 0 | Backend default. Recommended default: WARN. |
| UNRESOLVED_KITTING_ITEM_POLICY_WARN | 1 | Generate the item using a generic endpoint and return a generation issue. |
| UNRESOLVED_KITTING_ITEM_POLICY_FAIL | 2 | Fail the entire generation request. |
| UNRESOLVED_KITTING_ITEM_POLICY_SKIP | 3 | Omit the unresolved item and return a generation issue. |










<a name="product_v1_assembly_node-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/assembly_node.proto



<a name="product-v1-AssemblyNode"></a>

### AssemblyNode
TODO: add validation for: id, ...


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  | Name of this assembly node |
| parent_node_id | [string](#string) |  | Empty if root, otherwise set to parent AssemblyNode id. |
| kind | [NodeKind](#product-v1-NodeKind) |  |  |
| part_definition_id | [string](#string) |  |  |
| override_model_id | [string](#string) |  |  |
| local_pose | [geometry.v1.Pose](#geometry-v1-Pose) |  | The node&#39;s final pose relative to its parent (cobotar/protocol#50): in the frame of the node parent_node_id names, or, for the root node, in the product&#39;s frame (the frame of ProductDefinition.model_id, which a container slot holding the product places). Position in mm; orientation a unit quaternion (its squared length within 0.001 of 1), omitted for the identity. The node&#39;s frame is its parent&#39;s frame composed with this pose; its part&#39;s model sits in it, and its children are placed in it, also for a GROUP node. A pose relative to the product&#39;s frame or to another ancestor isn&#39;t allowed: a producer with such poses converts them before export. An omitted local_pose means the pose isn&#39;t known: consumers place the node in its parent&#39;s frame and may report it. |
| sequence_hint | [int32](#int32) |  | repeated string child_node_ids = 8; // Children of this node, their parent_node_id must be set to this.id |
| cad_occurrence_path | [string](#string) |  | CAD/BOM path if available, e.g. &#34;TopAssembly/DriveUnit:1/CoverSubAsm:1/Screw_M4x12:3&#34; |
| join_method_hint | [JoinMethod](#product-v1-JoinMethod) |  |  |
| insertion_offset_hint | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Offset from final pose to pre-insertion pose, in mm |
| approach_offset_hint | [geometry.v1.Vector3](#geometry-v1-Vector3) |  | Offset from final pose to preferred approach pose, in mm |
| optional | [bool](#bool) |  |  |
| applicability | [variance.v1.VariantCondition](#variance-v1-VariantCondition) |  | The node applies when this condition and every ancestor&#39;s hold, so it only says what the ancestors don&#39;t. Empty means it applies wherever its parent does. A node&#39;s condition names axes of one variant group only, so groups stay independent.

TODO: string or anchor reference_frame = 17; // allow tasks to anchor not just to a part but to features, e.g. insert screw into hole_1 |








<a name="product-v1-JoinMethod"></a>

### JoinMethod


| Name | Number | Description |
| ---- | ------ | ----------- |
| JOIN_METHOD_UNSPECIFIED | 0 | No join method hint is available. Generation/planning should infer the operation from other data if possible. |
| JOIN_METHOD_NONE | 1 | No physical joining operation is expected for this node, e.g. a logical grouping or already-integrated occurrence. |
| JOIN_METHOD_FASTEN | 2 | Part is joined using a fastener such as a screw, bolt, nut, rivet, clip, or similar hardware. |
| JOIN_METHOD_PRESS_FIT | 3 | Part is joined by interference/friction fit and usually requires controlled insertion force. |
| JOIN_METHOD_SNAP_FIT | 4 | Part is joined by elastic snap features and usually requires alignment followed by a snap-in motion. |
| JOIN_METHOD_ADHESIVE | 5 | Part is joined using glue, tape, sealant, or another bonding material. |
| JOIN_METHOD_WELD | 6 | Part is joined by welding or another permanent thermal/material fusion process. |
| JOIN_METHOD_PLACE | 7 | Part is placed at its final pose without an explicit joining operation beyond positioning. |



<a name="product-v1-NodeKind"></a>

### NodeKind
NodeKind defines what kind of structural element an AssemblyNode represents in the product structure.

CAD patterns should currently be expanded into individual PART_OCCURRENCE nodes, or represented as a
GROUP containing those occurrences. A dedicated PATTERN kind should only be reintroduced if the
protocol also gains fields that describe the pattern rule, count, spacing, transform, and contained
occurrence template.
NodeKind               Represents                    Physical part?   Has children?
GROUP                  logical grouping              ❌               ✅
PART_OCCURRENCE        single physical part instance ✅               ❌
SUBASSEMBLY_OCCURRENCE assembly containing parts     ✅               ✅

| Name | Number | Description |
| ---- | ------ | ----------- |
| NODE_KIND_UNSPECIFIED | 0 | Valid messages must use a specific kind. |
| NODE_KIND_GROUP | 1 | Logical grouping node with no physical part of its own. Useful for CAD folders, BOM groups, fastener groups, operation groups, or AR guidance groups. |
| NODE_KIND_PART_OCCURRENCE | 2 | Single physical occurrence of a PartDefinition. Has no children and should set part_definition_id. |
| NODE_KIND_SUBASSEMBLY_OCCURRENCE | 3 | Physical occurrence of an assembly that contains parts itself, hence it have child nodes. References a PartDefinition for the subassembly itself. |










<a name="product_v1_part_instance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/part_instance.proto



<a name="product-v1-PartInstance"></a>

### PartInstance



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| part_definition_id | [string](#string) |  |  |
| status | [common.v1.ResourceStatus](#common-v1-ResourceStatus) |  |  |
| location | [PartInstanceLocation](#product-v1-PartInstanceLocation) |  |  |
| quantity | [QuantityStatus](#product-v1-QuantityStatus) |  |  |






<a name="product-v1-PartInstanceLocation"></a>

### PartInstanceLocation
PartInstanceLocation describes the current location of a part instance.

A part may be inside a container slot, or directly located in a station/work
area if not currently stored in a container.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| container_instance_id | [string](#string) |  |  |
| slot_id | [string](#string) |  | Optional slot inside the container. |
| line_id | [string](#string) |  | Optional direct workspace location if not inside a container. |
| cell_id | [string](#string) |  | Optional direct workspace location if not inside a container. |
| station_id | [string](#string) |  | Optional direct workspace location if not inside a container. |
| pose | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  |  |






<a name="product-v1-PartInstances"></a>

### PartInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [PartInstance](#product-v1-PartInstance) | repeated |  |






<a name="product-v1-QuantityStatus"></a>

### QuantityStatus
QuantityStatus is a lightweight optional description of how much of a part
instance remains.

This is intentionally simple and optional. It is useful for consumables,
partial reels, partial kits, dispensed materials, or bags/boxes that are not
fully depleted yet.

For indivisible discrete parts, this field can be omitted entirely.
Examples:
	amount=3, unit=&#34;pcs&#34;, nominal_amount=25
	amount=125.0, unit=&#34;g&#34;, nominal_amount=500.0
	amount=7.2, unit=&#34;m&#34;, nominal_amount=20.0


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| amount | [double](#double) |  | Current amount left. |
| unit | [string](#string) |  | Optional unit such as &#34;pcs&#34;, &#34;g&#34;, &#34;ml&#34;, &#34;m&#34;, &#34;cm2&#34;. |
| nominal_amount | [double](#double) |  | Optional reference/original amount. |















<a name="product_v1_part_instance_requests-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/part_instance_requests.proto



<a name="product-v1-BulkCreatePartInstancesRequest"></a>

### BulkCreatePartInstancesRequest
BulkCreatePartInstancesRequest creates PartInstances from one or more
PartDefinitions and places every created instance at the same location.

This is primarily an authoring/study convenience operation. Runtime inventory
integrations may instead create or synchronize instances individually.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| parts | [PartInstanceBulkCreateSpec](#product-v1-PartInstanceBulkCreateSpec) | repeated | Parts and instance counts to create.

A PartDefinition should occur at most once in this list. The backend should reject duplicate part_definition_id values rather than silently combining them. |
| location | [PartInstanceLocation](#product-v1-PartInstanceLocation) |  | Initial location assigned to every created PartInstance.

The backend must verify that referenced line, cell, station, container instance, and container slot identifiers exist and are mutually consistent. |
| idempotency_key | [string](#string) |  | Optional client-generated key that makes retries of the complete request return the originally created instances instead of creating duplicates. |






<a name="product-v1-PartInstanceBulkCreateSpec"></a>

### PartInstanceBulkCreateSpec
PartInstanceBulkCreateSpec describes the instances to create for one
PartDefinition.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| part_definition_id | [string](#string) |  | Definition from which display information such as name and icon is copied. |
| instance_count | [uint32](#uint32) |  | Number of distinct PartInstances to create.

Use one instance per independently identifiable physical part. For example, instance_count=12 creates twelve bolt instances. |
| quantity_per_instance | [QuantityStatus](#product-v1-QuantityStatus) |  | Optional initial quantity carried by each created PartInstance.

This describes the contents of each instance, not the number of instances to create. For example, one lubricant bottle may have instance_count=1 and quantity_per_instance={amount: 500, unit: &#34;ml&#34;, nominal_amount: 500}.

Omit this for independently tracked discrete parts. |















<a name="variance_v1_variant_axis-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## variance/v1/variant_axis.proto



<a name="variance-v1-DerivedVariantOption"></a>

### DerivedVariantOption



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| option_id | [string](#string) |  |  |
| when | [VariantCondition](#variance-v1-VariantCondition) |  | The option applies when this condition holds, e.g. &#34;main_pcb: slots_2&#34; when &#34;connectivity: wifi_bt&#34; and &#34;memory: 32gb&#34;. It can&#39;t be empty. |






<a name="variance-v1-VariantAxis"></a>

### VariantAxis
VariantAxis is a dimension in which a product varies, e.g. connectivity,
memory or the colour of the case. An axis is either selected (chosen when a
process is loaded) or derived (has a derivation): its option follows from
the selected axes of its group, so it&#39;s never asked of the operator. Both
kinds can be used in applicability.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| options | [VariantOption](#variance-v1-VariantOption) | repeated |  |
| derivation | [VariantDerivation](#variance-v1-VariantDerivation) |  | Set for a derived axis, e.g. the main PCB, which follows from connectivity and memory. A derived axis has to be in a variant group, and its conditions only name selected axes of that group. |






<a name="variance-v1-VariantDerivation"></a>

### VariantDerivation
VariantDerivation gives, for each option of a derived axis, the condition
under which it applies. For every valid combination of the group&#39;s selected
axes exactly one condition holds; the backend checks this when the product
is saved.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| options | [DerivedVariantOption](#variance-v1-DerivedVariantOption) | repeated |  |






<a name="variance-v1-VariantOption"></a>

### VariantOption



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |















<a name="variance_v1_variant_group-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## variance/v1/variant_group.proto



<a name="variance-v1-VariantGroup"></a>

### VariantGroup
VariantGroup is a set of axes that depend on each other, e.g. connectivity,
memory and the main PCB that follows from them. Groups are independent: a
configuration is valid when each group&#39;s combination is valid. An axis
outside every group is a group of its own, in which every option is valid,
e.g. the colour of the case.

Within a group every combination of the selected axes is valid, except the
excluded ones, or, when allowed is given, only the allowed ones.

A select-at-load group (select_at_load) is chosen by the operator every time
a process is loaded, whatever named configuration is picked, e.g. the colour
or material of an interchangeable part (cobotar/protocol#35).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| axis_ids | [string](#string) | repeated |  |
| excluded | [VariantCondition](#variance-v1-VariantCondition) | repeated | Combinations that aren&#39;t valid, any of which rejects a configuration, e.g. &#34;connectivity: none&#34; and &#34;memory: 32gb&#34;. |
| allowed | [VariantConfiguration](#variance-v1-VariantConfiguration) | repeated | The only valid combinations, each selecting every selected axis of the group and nothing else (checked by ProductDefinition). Give it only when listing them is shorter than excluding the rest. |
| select_at_load | [bool](#bool) |  | The group is chosen when a process is loaded, never by a named configuration (cobotar/protocol#35): named configurations don&#39;t select its axes, and a load that names a configuration selects them separately (runtime.v1.ProcessLoadRequest.named_variant_choice). Its axes are all selected ones; a derived axis can&#39;t be in such a group (checked by ProductDefinition). |















<a name="product_v1_product_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/product_definition.proto



<a name="product-v1-ProductDefinition"></a>

### ProductDefinition
TODO: add validation for: root_node_id, nodes


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| variant_axes | [variance.v1.VariantAxis](#variance-v1-VariantAxis) | repeated |  |
| root_node_id | [string](#string) |  |  |
| nodes | [AssemblyNode](#product-v1-AssemblyNode) | repeated |  |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| variant_groups | [variance.v1.VariantGroup](#variance-v1-VariantGroup) | repeated | Groups of axes that depend on each other (cobotar/protocol#32). An axis outside every group is independent, and every option of it is valid. |
| configurations | [variance.v1.NamedVariantConfiguration](#variance-v1-NamedVariantConfiguration) | repeated | Configurations the product names, e.g. the rows of the configuration table, which an operator can pick when loading a process. They select every selected axis except those of select-at-load groups. |
| model_id | [string](#string) |  | A model of the whole product, e.g. the assembly exported from CAD, for its thumbnail in lists and a 3D preview; empty for none. For a product with variants it shows one configuration, such as the one the CAD design had active. It&#39;s only a picture of the product: the nodes and their parts&#39; models are what processes and the AR runtime use. |






<a name="product-v1-ProductDefinitions"></a>

### ProductDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ProductDefinition](#product-v1-ProductDefinition) | repeated |  |















<a name="resources_v1_model-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/model.proto



<a name="resources-v1-FileLocation"></a>

### FileLocation
Examples:
asset {
backend: MODEL_STORAGE_BACKEND_NATS_OBJECT_STORE
bucket: &#34;cobotar-assets&#34;
object_key: &#34;models/&lt;sha256 of the file&gt;/bracket.obj&#34;
filename: &#34;bracket.obj&#34;
content_type: &#34;model/obj&#34;
size_bytes: 123456
sha256: &#34;...&#34;
}
thumbnail {
backend: MODEL_STORAGE_BACKEND_NATS_OBJECT_STORE
bucket: &#34;cobotar-assets&#34;
object_key: &#34;thumbnails/&lt;sha256 of the file&gt;/bracket.png&#34;
filename: &#34;bracket.png&#34;
content_type: &#34;image/png&#34;
}

asset {
backend: MODEL_STORAGE_BACKEND_BUILT_IN
filename: &#34;models/robot_ur5e.glb&#34;
content_type: &#34;model/gltf-binary&#34;
}


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| backend | [ModelStorageBackend](#resources-v1-ModelStorageBackend) |  |  |
| bucket | [string](#string) |  |  |
| object_key | [string](#string) |  | storage identifier |
| uri | [string](#string) |  |  |
| filename | [string](#string) |  | original/display/download filename |
| content_type | [string](#string) |  | Examples: MODEL_ASSET_FORMAT_GLB → model/gltf-binary, MODEL_ASSET_FORMAT_GLTF → model/gltf&#43;json, MODEL_ASSET_FORMAT_OBJ → model/obj or text/plain, MODEL_ASSET_FORMAT_STL → model/stl, MODEL_ASSET_FORMAT_STEP → model/step, IMAGE_ASSET_FORMAT_PNG → image/png, IMAGE_ASSET_FORMAT_JPEG → image/jpeg, IMAGE_ASSET_FORMAT_WEBP → image/webp, ASSET_FORMAT_ZIP → application/zip, |
| size_bytes | [uint64](#uint64) |  |  |
| sha256 | [string](#string) |  |  |






<a name="resources-v1-ImageAssetRef"></a>

### ImageAssetRef



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| location | [FileLocation](#resources-v1-FileLocation) |  |  |
| format | [ImageAssetFormat](#resources-v1-ImageAssetFormat) |  |  |
| derived_from_model_asset_id | [string](#string) |  | Optional link to the model asset this image was generated from. Example: a PNG thumbnail can point to the GLB/OBJ it previews. |






<a name="resources-v1-ModelArtifact"></a>

### ModelArtifact



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| group | [ModelGroup](#resources-v1-ModelGroup) |  |  |
| asset | [ModelAssetRef](#resources-v1-ModelAssetRef) |  | Primary loadable model asset. |
| thumbnail | [ImageAssetRef](#resources-v1-ImageAssetRef) |  | Optional preview image. |
| alternatives | [ModelAssetRef](#resources-v1-ModelAssetRef) | repeated | Source, derived, preview, or collision model assets. |
| sidecars | [SidecarAssetRef](#resources-v1-SidecarAssetRef) | repeated |  |
| version | [string](#string) |  |  |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| content_hash | [string](#string) |  | Stable digest of the model artifact content graph, including primary asset, sidecars, asset.format, asset.unit, asset.up_axis, and asset.forward_axis. Used for cache invalidation and change detection. |






<a name="resources-v1-ModelArtifacts"></a>

### ModelArtifacts



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ModelArtifact](#resources-v1-ModelArtifact) | repeated |  |






<a name="resources-v1-ModelAssetRef"></a>

### ModelAssetRef



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| location | [FileLocation](#resources-v1-FileLocation) |  |  |
| format | [ModelAssetFormat](#resources-v1-ModelAssetFormat) |  |  |
| unit | [ModelUnit](#resources-v1-ModelUnit) |  | Unit used for the model geometry coordinates. Typically &#34;mm&#34;, &#34;cm&#34;, &#34;m&#34;, &#34;in&#34;, etc. Used to scale the model correctly when loading. |
| up_axis | [ModelAxis](#resources-v1-ModelAxis) |  | Defines which axis is &#34;up&#34; in the source asset coordinate system. Examples: Unity: Y, Blender: Z, many CAD systems: Z |
| forward_axis | [ModelAxis](#resources-v1-ModelAxis) |  | Defines which axis is &#34;forward&#34; in the source asset coordinate system. Examples: Unity: Z, Blender: -Y, many CAD systems: X/Y |
| role | [ModelAssetRole](#resources-v1-ModelAssetRole) |  |  |
| derived_from_asset_id | [string](#string) |  | Optional link to the source asset this asset was generated from. Example: a runtime GLB can point to the original imported OBJ/STEP asset. |






<a name="resources-v1-SidecarAssetRef"></a>

### SidecarAssetRef



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| location | [FileLocation](#resources-v1-FileLocation) |  |  |
| format | [SidecarAssetFormat](#resources-v1-SidecarAssetFormat) |  |  |
| associated_model_asset_id | [string](#string) |  | Optional link to the model asset this sidecar belongs to or was generated from. Example: an MTL can point to the OBJ it describes; a KTX2 texture can point to a GLB. |








<a name="resources-v1-ImageAssetFormat"></a>

### ImageAssetFormat


| Name | Number | Description |
| ---- | ------ | ----------- |
| IMAGE_ASSET_FORMAT_UNSPECIFIED | 0 |  |
| IMAGE_ASSET_FORMAT_PNG | 100 |  |
| IMAGE_ASSET_FORMAT_JPEG | 101 |  |
| IMAGE_ASSET_FORMAT_WEBP | 102 |  |
| IMAGE_ASSET_FORMAT_SVG | 103 |  |



<a name="resources-v1-ModelAssetFormat"></a>

### ModelAssetFormat


| Name | Number | Description |
| ---- | ------ | ----------- |
| MODEL_ASSET_FORMAT_UNSPECIFIED | 0 |  |
| MODEL_ASSET_FORMAT_GLB | 1 |  |
| MODEL_ASSET_FORMAT_GLTF | 2 |  |
| MODEL_ASSET_FORMAT_OBJ | 3 |  |
| MODEL_ASSET_FORMAT_FBX | 4 |  |
| MODEL_ASSET_FORMAT_STL | 5 |  |
| MODEL_ASSET_FORMAT_STEP | 6 |  |
| MODEL_ASSET_FORMAT_IGES | 7 |  |
| MODEL_ASSET_FORMAT_USD | 8 |  |
| MODEL_ASSET_FORMAT_USDZ | 9 |  |



<a name="resources-v1-ModelAssetRole"></a>

### ModelAssetRole


| Name | Number | Description |
| ---- | ------ | ----------- |
| MODEL_ASSET_ROLE_UNSPECIFIED | 0 |  |
| MODEL_ASSET_ROLE_RUNTIME | 1 | Preferred asset for runtime loading in clients such as Unity. |
| MODEL_ASSET_ROLE_SOURCE | 2 | Original/source CAD or mesh asset imported into the system. |
| MODEL_ASSET_ROLE_DERIVED | 3 | Converted representation derived from another asset. |
| MODEL_ASSET_ROLE_PREVIEW | 4 | Lower-detail representation used for preview, web viewers, or performance. |
| MODEL_ASSET_ROLE_COLLISION | 5 | Collision/physics proxy representation. |



<a name="resources-v1-ModelAxis"></a>

### ModelAxis


| Name | Number | Description |
| ---- | ------ | ----------- |
| MODEL_AXIS_UNSPECIFIED | 0 |  |
| MODEL_AXIS_POSITIVE_X | 1 |  |
| MODEL_AXIS_NEGATIVE_X | 2 |  |
| MODEL_AXIS_POSITIVE_Y | 3 |  |
| MODEL_AXIS_NEGATIVE_Y | 4 |  |
| MODEL_AXIS_POSITIVE_Z | 5 |  |
| MODEL_AXIS_NEGATIVE_Z | 6 |  |



<a name="resources-v1-ModelGroup"></a>

### ModelGroup


| Name | Number | Description |
| ---- | ------ | ----------- |
| MODEL_GROUP_UNSPECIFIED | 0 |  |
| MODEL_GROUP_PRODUCT | 10 |  |
| MODEL_GROUP_SUB_ASSEMBLY | 11 |  |
| MODEL_GROUP_PART | 12 |  |
| MODEL_GROUP_TOOL | 20 |  |
| MODEL_GROUP_ROBOT | 30 |  |
| MODEL_GROUP_CONTAINER | 40 |  |
| MODEL_GROUP_ASSET | 50 |  |



<a name="resources-v1-ModelStorageBackend"></a>

### ModelStorageBackend


| Name | Number | Description |
| ---- | ------ | ----------- |
| MODEL_STORAGE_BACKEND_UNSPECIFIED | 0 |  |
| MODEL_STORAGE_BACKEND_BUILT_IN | 1 |  |
| MODEL_STORAGE_BACKEND_NATS_OBJECT_STORE | 2 |  |
| MODEL_STORAGE_BACKEND_S3 | 3 |  |
| MODEL_STORAGE_BACKEND_MINIO | 4 |  |
| MODEL_STORAGE_BACKEND_LOCAL_FILE | 5 |  |
| MODEL_STORAGE_BACKEND_EXTERNAL_URL | 6 |  |



<a name="resources-v1-ModelUnit"></a>

### ModelUnit


| Name | Number | Description |
| ---- | ------ | ----------- |
| MODEL_UNIT_UNSPECIFIED | 0 |  |
| MODEL_UNIT_MILLIMETER | 1 | Metric |
| MODEL_UNIT_CENTIMETER | 2 |  |
| MODEL_UNIT_METER | 3 |  |
| MODEL_UNIT_KILOMETER | 4 |  |
| MODEL_UNIT_INCH | 10 | Imperial |
| MODEL_UNIT_FOOT | 11 |  |
| MODEL_UNIT_YARD | 12 |  |
| MODEL_UNIT_MICROMETER | 20 | CAD / scientific |



<a name="resources-v1-SidecarAssetFormat"></a>

### SidecarAssetFormat


| Name | Number | Description |
| ---- | ------ | ----------- |
| SIDECAR_ASSET_FORMAT_UNSPECIFIED | 0 |  |
| SIDECAR_ASSET_FORMAT_MTL | 81 |  |
| SIDECAR_ASSET_FORMAT_BASIS | 82 |  |
| SIDECAR_ASSET_FORMAT_KTX2 | 83 |  |
| SIDECAR_ASSET_FORMAT_ZIP | 84 |  |










<a name="resources_v1_model_requests-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/model_requests.proto



<a name="resources-v1-CreateModelArtifact"></a>

### CreateModelArtifact
CreateModelArtifact creates a model from uploaded files (edit.model.add,
cobotar/protocol#10). It holds only what a person or an exporter knows. The
backend builds the ModelArtifact from it: the IDs, the runtime role of the
primary asset, the file locations with size, digest and content type, and
the content hash. A model with the same content hash is reused: the reply
says UNCHANGED and carries its ID.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| group | [ModelGroup](#resources-v1-ModelGroup) |  |  |
| version | [string](#string) |  |  |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| asset | [UploadedObject](#resources-v1-UploadedObject) |  | The primary model file, uploaded under models/. |
| format | [ModelAssetFormat](#resources-v1-ModelAssetFormat) |  | The asset&#39;s format. Unspecified: taken from the file extension (.glb, .gltf, .obj, .fbx, .stl, .step/.stp, .iges/.igs, .usd, .usdz). |
| unit | [ModelUnit](#resources-v1-ModelUnit) |  | The unit and axes of the asset&#39;s coordinates, set together. Required, except for glTF and GLB assets (by format, or by extension when format is unspecified), which default to the glTF convention: metres, &#43;Y up, &#43;Z forward. |
| up_axis | [ModelAxis](#resources-v1-ModelAxis) |  |  |
| forward_axis | [ModelAxis](#resources-v1-ModelAxis) |  |  |
| sidecars | [UploadedObject](#resources-v1-UploadedObject) | repeated | Files the asset needs, such as an OBJ&#39;s MTL, uploaded under sidecars/. Their format is taken from the file extension (.mtl, .basis, .ktx2, .zip). |
| thumbnail | [UploadedObject](#resources-v1-UploadedObject) |  | An optional preview image, uploaded under thumbnails/. Its format is taken from the file extension (.png, .jpg/.jpeg, .webp, .svg). |






<a name="resources-v1-UploadedObject"></a>

### UploadedObject
UploadedObject is a file that a client put in a model object store bucket
(a NATS JetStream object store) before naming it in a request
(cobotar/protocol#31).

Keys are content-addressed: &lt;kind&gt;/&lt;sha256&gt;/&lt;filename&gt;, where kind is
&#34;models&#34;, &#34;sidecars&#34; or &#34;thumbnails&#34;, sha256 is the lowercase hex SHA-256 of
the file&#39;s content, and filename is the file&#39;s original name. So that a key
can be saved as a file on any system, the file name is limited to ASCII
letters, digits, spaces, dots, underscores and hyphens, starts with a letter
or digit (no &#34;.&#34; or &#34;..&#34;), ends with an extension, and isn&#39;t a name Windows
reserves (CON, PRN, AUX, NUL, COM1-9, LPT1-9, with any extension). Clients
replace other characters, e.g. with underscores. An object at a
key never changes: a client uploads a file only when no object has its key,
and a changed file gets another key, so a file that a model points at is
never overwritten. Files that belong together (an OBJ and the MTL its
mtllib names) keep their names, so they still find each other when they&#39;re
downloaded side by side.

The backend checks that the object exists and that its content matches the
digest in the key, and fills in size, digest and content type.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| bucket | [string](#string) |  |  |
| object_key | [string](#string) |  |  |















<a name="service_v1_response-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## service/v1/response.proto



<a name="service-v1-Response"></a>

### Response



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| success | [bool](#bool) |  | True if the request was carried out, false if an error occurred |
| message | [string](#string) |  | Human-readable status or error summary. It may be empty when validation_violations contains the complete error details. |
| main_modified_id | [string](#string) |  | Might contain an ID of the entity that mainly was modified (added, updated, deleted) |
| status | [MutationStatus](#service-v1-MutationStatus) |  |  |
| validation_violations | [ValidationViolation](#service-v1-ValidationViolation) | repeated |  |






<a name="service-v1-ValidationViolation"></a>

### ValidationViolation



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| field_path | [string](#string) |  | Empty for message-level violations. Otherwise, a protobuf field path, using snake_case field names, for example &#34;items[0].name&#34;. |
| message | [string](#string) |  |  |
| rule_id | [string](#string) |  | Optional because validators are not guaranteed to supply a stable rule ID. |








<a name="service-v1-MutationStatus"></a>

### MutationStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| MUTATION_STATUS_UNSPECIFIED | 0 |  |
| MUTATION_STATUS_CREATED | 1 |  |
| MUTATION_STATUS_UPDATED | 2 |  |
| MUTATION_STATUS_UNCHANGED | 3 |  |
| MUTATION_STATUS_DELETED | 4 |  |










<a name="product_v1_product_import-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## product/v1/product_import.proto



<a name="product-v1-ImportProduct"></a>

### ImportProduct
ImportProduct creates or updates a product with its models and parts in one
request (edit.product.import, cobotar/protocol#31), e.g. an export from a
CAD tool. The product is optional: without it, the import creates or updates
only the models and parts. The backend applies it in one unit of work: it
changes everything or nothing. The files are uploaded first (see
resources.v1.UploadedObject).

The models, part families and parts have keys, which are only valid within
the request: a part names its default model by model_key and its families by
family_key (ImportedPart.families), and an assembly node names its part by
the part&#39;s key in part_definition_id.

Importing again is matched by external reference. An imported part or
product that has an external reference (system and external_id) of an
existing part or product updates that one instead of creating another. An
updated part gets a new revision, so runs pinned to its earlier revision
keep that one (cobotar/protocol#19). Models are matched by content hash, not
by external reference: a model whose files changed is a new model, which the
part&#39;s new revision points to, while the earlier model stays for the
earlier revision. Part families are matched by external reference like
parts (cobotar/protocol#36). A part, family or product without external
references is always created. An import is refused when two of its parts or
two of its families share a reference, or when one reference matches
several existing parts, families or products. product_mode says whether the
product updates the one it matches or is a new product (ProductImportMode,
cobotar/protocol#44); parts and families are matched in every mode.

An imported part&#39;s memberships follow ImportedPart.families, and an import
only changes the memberships of the families it carries
(ImportProduct.families): when ImportedPart.families is absent, an updated
part keeps all its memberships (so an exporter that doesn&#39;t know about
families leaves them alone); when it&#39;s present, the part&#39;s memberships of
the import&#39;s families become its items (an empty list removes them), and
its memberships of other families, e.g. ones added in another client, are
kept. To take a part out of a family, an import carries the family. An
imported family
is created or updated with the request&#39;s dimensions, under the same rules
as other changes to a family (PartFamily): a family with members keeps its
dimension keys, so an import that adds or removes a dimension of such a
family is refused.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| models | [ImportedModel](#product-v1-ImportedModel) | repeated |  |
| parts | [ImportedPart](#product-v1-ImportedPart) | repeated |  |
| product | [ProductDefinition](#product-v1-ProductDefinition) |  | The product, if the import has one. Its nodes name their parts by key in part_definition_id. |
| product_model_key | [string](#string) |  | The key of the product&#39;s model (ProductDefinition.model_id) in the request, e.g. the whole assembly with its thumbnail; empty for none, which keeps the model of the product the import updates. |
| families | [ImportedPartFamily](#product-v1-ImportedPartFamily) | repeated | The part families the parts name by key in ImportedPart.families. |
| product_mode | [ProductImportMode](#product-v1-ProductImportMode) |  | What the product does with the product it matches by external reference; required when the import has a product. |






<a name="product-v1-ImportProductResult"></a>

### ImportProductResult
ImportProductResult answers an ImportProduct that was applied. A refused
import is answered with a failed service.v1.Response.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| product | [ImportedEntity](#product-v1-ImportedEntity) |  | Set when the import had a product. |
| models | [ImportedEntity](#product-v1-ImportedEntity) | repeated | One per model of the request, in its order. |
| parts | [ImportedEntity](#product-v1-ImportedEntity) | repeated | One per part of the request, in its order. |
| families | [ImportedEntity](#product-v1-ImportedEntity) | repeated | One per part family of the request, in its order. |
| replaced_product | [ImportedEntity](#product-v1-ImportedEntity) |  | With PRODUCT_IMPORT_MODE_NEW_TAKES_OVER, the product that lost its references to the new one (UPDATED); unset otherwise. |






<a name="product-v1-ImportedEntity"></a>

### ImportedEntity
ImportedEntity is what an import did with one model, part family, part or
product: CREATED, UPDATED (a part&#39;s or family&#39;s new revision, or the
product), or UNCHANGED (an existing model with the same content, or a part,
family or product that matched and didn&#39;t change).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  | Empty for the product. |
| id | [string](#string) |  |  |
| status | [service.v1.MutationStatus](#service-v1-MutationStatus) |  |  |






<a name="product-v1-ImportedModel"></a>

### ImportedModel
ImportedModel is a model of an ImportProduct, with its key in the request.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| model | [resources.v1.CreateModelArtifact](#resources-v1-CreateModelArtifact) |  |  |






<a name="product-v1-ImportedPart"></a>

### ImportedPart
ImportedPart is a part definition of an ImportProduct, with its key in the
request. The part has no id, revision, default_model_id or families: it&#39;s
matched by external reference, names its default model by model_key and its
families by key in families.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| part | [PartDefinition](#product-v1-PartDefinition) |  |  |
| model_key | [string](#string) |  | The key of the part&#39;s default model in the request; empty for none. |
| families | [ImportedPartFamilyMemberships](#product-v1-ImportedPartFamilyMemberships) |  | The part&#39;s families (ImportProduct.families, by key), with its value for each of their dimensions. Absent keeps the memberships of the part the import updates. Present sets its memberships of the import&#39;s families to these (present but empty removes them) and keeps its memberships of other families. Together with those, the part is in at most one family of each kind. |






<a name="product-v1-ImportedPartFamily"></a>

### ImportedPartFamily
ImportedPartFamily is a part family of an ImportProduct, with its key in the
request. The family has no id or revision: it&#39;s matched by external
reference.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| family | [PartFamily](#product-v1-PartFamily) |  |  |






<a name="product-v1-ImportedPartFamilyMembership"></a>

### ImportedPartFamilyMembership
ImportedPartFamilyMembership is a PartFamilyMembership of an imported part,
naming the family by its key in the request.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| family_key | [string](#string) |  |  |
| values | [ImportedPartFamilyMembership.ValuesEntry](#product-v1-ImportedPartFamilyMembership-ValuesEntry) | repeated | The part&#39;s value for each dimension of the family, by dimension key. |






<a name="product-v1-ImportedPartFamilyMembership-ValuesEntry"></a>

### ImportedPartFamilyMembership.ValuesEntry



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [string](#string) |  |  |






<a name="product-v1-ImportedPartFamilyMemberships"></a>

### ImportedPartFamilyMemberships
ImportedPartFamilyMemberships wraps an imported part&#39;s memberships, so an
import can tell &#34;leave them&#34; (absent) from &#34;none of the import&#39;s families&#34;
(present, empty).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ImportedPartFamilyMembership](#product-v1-ImportedPartFamilyMembership) | repeated |  |








<a name="product-v1-ProductImportMode"></a>

### ProductImportMode
ProductImportMode is what an imported product does with the existing product
that has one of its external references (cobotar/protocol#44). The importer
always sends the product&#39;s references; the mode decides what the backend
does with them. Parts and part families are matched and updated in every
mode, since other entities name them.

| Name | Number | Description |
| ---- | ------ | ----------- |
| PRODUCT_IMPORT_MODE_UNSPECIFIED | 0 |  |
| PRODUCT_IMPORT_MODE_UPDATE | 1 | Update the product with the reference, or create it when there is none. Later imports update it. |
| PRODUCT_IMPORT_MODE_NEW_TAKES_OVER | 2 | Create a new product with the references, which later imports update. The product that had them loses those references, and keeps its contents and recipes; &#34; (replaced)&#34; is appended to its name and a line naming the new product to its description, and ImportProductResult.replaced_product names it. Without such a product, the new one is created as with UPDATE. |
| PRODUCT_IMPORT_MODE_NEW_DETACHED | 3 | Create a new product without the references, as a one-off copy. Later imports keep updating the product that has them. |










<a name="resources_v1_asset_adapter_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/asset_adapter_definition.proto



<a name="resources-v1-AssetAdapterDefinition"></a>

### AssetAdapterDefinition
AssetAdapterDefinition describes the capabilities supplied by one adapter
implementation independently of any connected asset instance.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| adapter_type | [string](#string) |  | Stable implementation name reported by the adapter, e.g. &#34;camera.opencv&#34;. |
| supported_asset_types | [AssetType](#resources-v1-AssetType) | repeated |  |
| commands | [AssetAdapterCommandCapability](#resources-v1-AssetAdapterCommandCapability) | repeated |  |
| telemetry | [AssetAdapterTelemetryCapability](#resources-v1-AssetAdapterTelemetryCapability) | repeated |  |
| signals | [common.v1.SignalDefinition](#common-v1-SignalDefinition) | repeated | Signals known before an asset instance connects. Standard signals use a common semantic; adapter-specific signals leave semantic unspecified. |
| status | [common.v1.CatalogStatus](#common-v1-CatalogStatus) |  | How far the definition can be relied on (cobotar/protocol#40), e.g. EXPERIMENTAL while no adapter implements it yet. |
| status_issue | [string](#string) |  | The issue that keeps the definition from ACTIVE, e.g. &#34;cobotar/Authoring#5&#34;: required unless the status is ACTIVE. |






<a name="resources-v1-AssetAdapterDefinitions"></a>

### AssetAdapterDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [AssetAdapterDefinition](#resources-v1-AssetAdapterDefinition) | repeated |  |















<a name="resources_v1_asset_instance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/asset_instance.proto



<a name="resources-v1-AssetInstance"></a>

### AssetInstance



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| asset_definition_id | [string](#string) |  |  |
| status | [common.v1.ResourceStatus](#common-v1-ResourceStatus) |  |  |






<a name="resources-v1-AssetInstances"></a>

### AssetInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [AssetInstance](#resources-v1-AssetInstance) | repeated |  |















<a name="resources_v1_placement-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/placement.proto



<a name="resources-v1-AssetPlacement"></a>

### AssetPlacement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| asset_instance_id | [string](#string) |  |  |
| pose | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | Optional placement pose relative to station/cell frame. |
| comment | [string](#string) |  |  |






<a name="resources-v1-MarkerPlacement"></a>

### MarkerPlacement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| marker_instance_id | [string](#string) |  |  |
| pose | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | Optional pose override if needed for station/cell-local placement. |
| comment | [string](#string) |  |  |






<a name="resources-v1-RobotPlacement"></a>

### RobotPlacement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_instance_id | [string](#string) |  |  |
| pose | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | Optional robot base pose relative to station/cell frame. |
| comment | [string](#string) |  |  |






<a name="resources-v1-ToolPlacement"></a>

### ToolPlacement



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| tool_instance_id | [string](#string) |  |  |
| pose | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | Optional placement pose relative to station/cell frame. |
| comment | [string](#string) |  |  |















<a name="resources_v1_cell_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/cell_definition.proto



<a name="resources-v1-CellDefinition"></a>

### CellDefinition
CellDefinition describes an operational grouping of stations and shared
resources inside a line.

A cell is useful when multiple stations share workers, robots, assets,
safety boundaries, or scheduling constraints. It gives the model a clear
middle layer between line-level routing and station-level execution.

Typical cell responsibilities:
- group stations into a shared execution/safety zone
- own resources that are shared across several stations
- expose operational state and capacity above individual stations
- act as an optional target/selector scope for loaders and planners

Static resources such as tools, assets, robots, and markers are owned by
the workspace (station/cell) rather than the instance itself.
This makes workspace composition explicit and avoids duplicating placement
ownership across both the resource instance and the workspace.

Dynamic resources such as workers, containers, and part instances own their
current location because they move independently through the system.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| status | [CellStatus](#resources-v1-CellStatus) |  | Current operational availability of the cell as a whole. |
| max_concurrent_processes | [int32](#int32) |  | Maximum number of active (READY or IN_PROGRESS) ProcessRuns this cell should host concurrently. Queued runs don&#39;t count. 0 means unlimited. |
| allow_queued_process | [bool](#bool) |  | If true, loaders may create queued ProcessRuns when the cell is BUSY. |
| station_ids | [string](#string) | repeated | Stations belonging to this cell. |
| tools | [ToolPlacement](#resources-v1-ToolPlacement) | repeated | Shared tools mounted, parked, or otherwise directly available here. |
| robots | [RobotPlacement](#resources-v1-RobotPlacement) | repeated | Robots shared across multiple stations inside the cell. |
| assets | [AssetPlacement](#resources-v1-AssetPlacement) | repeated | Shared assets such as cameras, HMIs, or feeders serving several stations. |
| markers | [MarkerPlacement](#resources-v1-MarkerPlacement) | repeated | Markers shared for this cell for localization, AR anchoring, or identification. |
| frame | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | Cell-local reference frame or zone anchor. |
| revision | [uint64](#uint64) |  | Revision of the cell, set by the backend: it increases with every change. An update has to carry the revision of the cell it was based on, and is refused if the cell changed since, so no edit is lost silently. Ignored on create (cobotar/Authoring#67). |






<a name="resources-v1-CellDefinitions"></a>

### CellDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [CellDefinition](#resources-v1-CellDefinition) | repeated |  |








<a name="resources-v1-CellStatus"></a>

### CellStatus
CellStatus describes whether a cell can currently accept or host work.

A cell is typically a grouping of stations and related resources. The loader
can use this status to quickly reject or prefer a cell before evaluating
individual stations.

Status should be interpreted as:
- OPEN    -&gt; cell can accept new work now
- BUSY    -&gt; cell is occupied; queueing may still be possible
- CLOSED  -&gt; cell is intentionally unavailable
- BLOCKED -&gt; cell is unavailable due to fault, safety state, maintenance,
             or other blocking condition

This field is operational and should be considered together with
max_concurrent_processes and the status of contained stations.

When max_concurrent_processes is greater than 0, the backend sets OPEN and
BUSY from the number of active runs in this cell. Otherwise OPEN and BUSY
are set by hand. CLOSED and BLOCKED are always set by hand.

| Name | Number | Description |
| ---- | ------ | ----------- |
| CELL_STATUS_UNSPECIFIED | 0 |  |
| CELL_STATUS_OPEN | 1 | Cell can accept new work now. |
| CELL_STATUS_BUSY | 2 | Cell is currently occupied by one or more active runs. Depending on policy, new runs may still be queued. |
| CELL_STATUS_CLOSED | 3 | Cell is intentionally unavailable for loading or running work. |
| CELL_STATUS_BLOCKED | 4 | Cell is temporarily unavailable due to fault, interlock, maintenance state, or similar blocking condition. |










<a name="resources_v1_container_import-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/container_import.proto



<a name="resources-v1-ImportContainer"></a>

### ImportContainer
ImportContainer creates or updates a container definition with its model in
one request (edit.container_definition.import, cobotar/protocol#42), e.g. a
fixture or tray exported from a CAD tool. The backend applies it in one unit
of work: it changes everything or nothing. The model&#39;s files are uploaded
first (see UploadedObject).

Importing again is matched by external reference: a container with an
external reference (system and external_id) of an existing container
updates that one instead of creating another. A container without external
references is always created. An import is refused when one reference
matches several existing containers.

The import owns the container&#39;s name, type and model, its list of slots
(slots it doesn&#39;t carry are removed), and each slot&#39;s name, type, pose, size
and supported products, parts and part families. The container&#39;s and each
slot&#39;s icon, description and constraints are set when the import gives
them; empty ones keep what the updated container has, e.g. constraints
added in web-cobotar. Slots are matched by id, so recipes and runs that
name a slot keep it as long as its id stays the same.

The items a slot holds usually come from other imports (a product or part
exported from another document), so a slot can name them by external
reference in slot_references; the backend resolves each reference to the
existing product, part or part family and adds it to the slot&#39;s supported
IDs. An import is refused when a reference matches no entity, or several.
IDs the import knows can be given directly in the slot&#39;s supported_* lists.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| container | [ContainerDefinition](#resources-v1-ContainerDefinition) |  | The container, without id or model_id. Its slots&#39; poses and sizes are in mm in the frame of the model (see ContainerSlotDefinition). |
| model | [CreateModelArtifact](#resources-v1-CreateModelArtifact) |  | The container&#39;s model, from uploaded files. Absent keeps the model of the container the import updates (none for a new container). A model with the same content as an existing one is reused. |
| slot_references | [ImportedSlotReferences](#resources-v1-ImportedSlotReferences) | repeated | Products, parts and part families the slots hold, by external reference. |






<a name="resources-v1-ImportContainerResult"></a>

### ImportContainerResult
ImportContainerResult answers an ImportContainer that was applied. A
refused import is answered with a failed service.v1.Response.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| container_id | [string](#string) |  | The container&#39;s ID, and whether it was CREATED, UPDATED or UNCHANGED. |
| container_status | [service.v1.MutationStatus](#service-v1-MutationStatus) |  |  |
| model_id | [string](#string) |  | The model&#39;s ID and status (UNCHANGED for an existing model with the same content); empty when the import had no model. |
| model_status | [service.v1.MutationStatus](#service-v1-MutationStatus) |  |  |






<a name="resources-v1-ImportedSlotReferences"></a>

### ImportedSlotReferences
ImportedSlotReferences names the items one slot of an ImportContainer holds
by their external references. Each reference has to match exactly one
existing entity of its kind.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| slot_id | [string](#string) |  |  |
| products | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated | Products the slot holds, e.g. the product an exported fixture design inserts: added to supported_product_definition_ids. |
| parts | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated | Parts the slot holds: added to supported_part_definition_ids. |
| part_families | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated | Part families whose members the slot holds: added to supported_part_family_ids. |















<a name="resources_v1_container_instance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/container_instance.proto



<a name="resources-v1-ContainerInstance"></a>

### ContainerInstance
ContainerInstance represents a concrete container in a station/cell.

Examples:
- the actual shelf bin mounted in station A
- the actual pallet currently loaded on an indexing table
- the actual jig installed on a workbench


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identifier of the concrete container instance. |
| name | [string](#string) |  | Display name of the instance. Often copied from the definition, but may be station-specific. |
| icon | [string](#string) |  | UI icon for the instance. |
| description | [string](#string) |  | Human-readable description of this particular instance. |
| container_definition_id | [string](#string) |  | The reusable container definition that this instance realizes. |
| status | [common.v1.ResourceStatus](#common-v1-ResourceStatus) |  | Operational status such as available, disabled, or faulted. |
| location | [ContainerLocation](#resources-v1-ContainerLocation) |  | Dynamic location of the container instance. |






<a name="resources-v1-ContainerInstances"></a>

### ContainerInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ContainerInstance](#resources-v1-ContainerInstance) | repeated | List wrapper used for transport/query responses. |






<a name="resources-v1-ContainerLocation"></a>

### ContainerLocation



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| line_id | [string](#string) |  |  |
| cell_id | [string](#string) |  |  |
| station_id | [string](#string) |  | Station/cell where this container currently belongs or is mounted. |
| pose | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  |  |















<a name="resources_v1_device-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/device.proto



<a name="resources-v1-DeviceHeartbeat"></a>

### DeviceHeartbeat



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| device_uuid | [string](#string) |  |  |
| battery_level | [int32](#int32) |  |  |
| battery_status | [DeviceBatteryStatus](#resources-v1-DeviceBatteryStatus) |  |  |






<a name="resources-v1-DeviceMessage"></a>

### DeviceMessage
DeviceMessage hold basic information about AR-devices, such as a HoloLens2


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [DeviceType](#resources-v1-DeviceType) |  |  |
| device_uuid | [string](#string) |  |  |
| status | [DeviceStatus](#resources-v1-DeviceStatus) |  |  |
| battery_level | [int32](#int32) |  |  |
| battery_status | [DeviceBatteryStatus](#resources-v1-DeviceBatteryStatus) |  |  |
| equipped_by_worker_id | [string](#string) |  |  |






<a name="resources-v1-DeviceMessages"></a>

### DeviceMessages



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| devices | [DeviceMessage](#resources-v1-DeviceMessage) | repeated |  |








<a name="resources-v1-DeviceBatteryStatus"></a>

### DeviceBatteryStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| DEVICE_BATTERY_STATUS_UNSPECIFIED | 0 | The device&#39;s battery status cannot be determined. If battery status is not available on your target platform, SystemInfo.batteryStatus will return this value. |
| DEVICE_BATTERY_STATUS_CHARGING | 1 | Device is plugged in and charging. |
| DEVICE_BATTERY_STATUS_DISCHARGING | 2 | Device is unplugged and discharging. |
| DEVICE_BATTERY_STATUS_NOT_CHARGING | 3 | Device is plugged in, but is not charging. |
| DEVICE_BATTERY_STATUS_FULL | 4 | Device is plugged in and the battery is full. |



<a name="resources-v1-DeviceStatus"></a>

### DeviceStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| DEVICE_STATUS_UNSPECIFIED | 0 |  |
| DEVICE_STATUS_ONLINE | 1 |  |
| DEVICE_STATUS_OFFLINE | 2 |  |



<a name="resources-v1-DeviceType"></a>

### DeviceType


| Name | Number | Description |
| ---- | ------ | ----------- |
| DEVICE_TYPE_UNSPECIFIED | 0 |  |
| DEVICE_TYPE_HOLOLENS2 | 1 |  |
| DEVICE_TYPE_PHONE | 2 |  |
| DEVICE_TYPE_TABLET | 3 |  |
| DEVICE_TYPE_PC | 4 |  |










<a name="resources_v1_line_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/line_definition.proto



<a name="resources-v1-LineDefinition"></a>

### LineDefinition
LineDefinition describes the highest operational routing context for loading
and dispatching work.

A line groups cells and/or stations into a production area that can be
targeted by ProcessLoadRequest. Loaders typically resolve a concrete cell and
station within the selected line.

Typical line responsibilities:
- act as the top-level routing target for process loading
- expose high-level operational status and capacity
- contain one or more cells and/or directly attached stations
- provide a coarse operational boundary for planning and dispatch


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| type | [LineType](#resources-v1-LineType) |  | Broad line classification. Keep optional until concrete line types are introduced. |
| status | [LineStatus](#resources-v1-LineStatus) |  | Current operational availability of the line as a whole. |
| max_concurrent_processes | [int32](#int32) |  | Maximum number of active (READY or IN_PROGRESS) ProcessRuns this line should host concurrently. Queued runs don&#39;t count. 0 means unlimited. |
| cell_ids | [string](#string) | repeated | Cells belonging to this line. |
| station_ids | [string](#string) | repeated | Optional directly attached stations when a line references stations without an intermediate cell. |






<a name="resources-v1-LineDefinitions"></a>

### LineDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [LineDefinition](#resources-v1-LineDefinition) | repeated |  |








<a name="resources-v1-LineStatus"></a>

### LineStatus
LineStatus describes whether a production line can currently accept work.

A line is a higher-level operational grouping of cells and/or stations.
The loader can use this status as an early gate before checking specific
cells, stations, and resources.

Status should be interpreted as:
- OPEN    -&gt; line can accept new work now
- BUSY    -&gt; line is operational but currently occupied; queueing may still
             be allowed
- CLOSED  -&gt; line is intentionally unavailable
- BLOCKED -&gt; line is unavailable due to fault, safety state, maintenance,
             or similar blocking condition

This field is operational and should be considered together with
max_concurrent_processes and the statuses of child cells/stations.

When max_concurrent_processes is greater than 0, the backend sets OPEN and
BUSY from the number of active runs in this line. Otherwise OPEN and BUSY
are set by hand. CLOSED and BLOCKED are always set by hand.

| Name | Number | Description |
| ---- | ------ | ----------- |
| LINE_STATUS_UNSPECIFIED | 0 |  |
| LINE_STATUS_OPEN | 1 | Line can accept new work now. |
| LINE_STATUS_BUSY | 2 | Line is currently occupied by one or more active runs. Depending on policy, new runs may still be queued. |
| LINE_STATUS_CLOSED | 3 | Line is intentionally unavailable for loading or running work. |
| LINE_STATUS_BLOCKED | 4 | Line is temporarily unavailable due to fault, interlock, maintenance state, or similar blocking condition. |



<a name="resources-v1-LineType"></a>

### LineType


| Name | Number | Description |
| ---- | ------ | ----------- |
| LINE_TYPE_UNSPECIFIED | 0 |  |










<a name="resources_v1_marker_instance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/marker_instance.proto



<a name="resources-v1-MarkerInstance"></a>

### MarkerInstance



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| marker_text | [string](#string) |  | Text on the physical marker (QR-code) |
| type | [MarkerType](#resources-v1-MarkerType) |  |  |
| confirm_instantiate | [bool](#bool) |  | If true, the user must confirm that he/she want to instantiate the environment(s) associated with this marker. |
| status | [common.v1.ResourceStatus](#common-v1-ResourceStatus) |  |  |






<a name="resources-v1-MarkerInstances"></a>

### MarkerInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| markers | [MarkerInstance](#resources-v1-MarkerInstance) | repeated |  |








<a name="resources-v1-MarkerType"></a>

### MarkerType


| Name | Number | Description |
| ---- | ------ | ----------- |
| MARKER_TYPE_UNSPECIFIED | 0 |  |
| MARKER_TYPE_QR_CODE | 1 |  |










<a name="resources_v1_robot_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/robot_definition.proto



<a name="resources-v1-DefaultRobotSkill"></a>

### DefaultRobotSkill



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| skill_id | [string](#string) |  |  |
| level | [capability.v1.SkillLevel](#capability-v1-SkillLevel) |  |  |






<a name="resources-v1-RobotDefinition"></a>

### RobotDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Autogenerated id |
| name | [string](#string) |  | Name of the robot |
| icon | [string](#string) |  | Optional icon representing the robot |
| description | [string](#string) |  | Optional description of the robot |
| type | [RobotType](#resources-v1-RobotType) |  | Required type of robot |
| coupler_model_id | [string](#string) |  | Tool mounting capability |
| supported_tool_definition_ids | [string](#string) | repeated |  |
| default_tool_definition_id | [string](#string) |  |  |
| tool_slots | [int32](#int32) |  |  |
| capability_profile | [capability.v1.CapabilityProfile](#capability-v1-CapabilityProfile) |  |  |
| default_skills | [DefaultRobotSkill](#resources-v1-DefaultRobotSkill) | repeated |  |
| robot_adapter_definition_id | [string](#string) |  | Selects the static adapter implementation and capability contract used by every instance of this robot definition. |






<a name="resources-v1-RobotDefinitions"></a>

### RobotDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [RobotDefinition](#resources-v1-RobotDefinition) | repeated |  |








<a name="resources-v1-RobotType"></a>

### RobotType


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_TYPE_UNSPECIFIED | 0 |  |
| ROBOT_TYPE_UR3E | 10 |  |
| ROBOT_TYPE_UR5E | 11 |  |
| ROBOT_TYPE_UR10E | 12 |  |
| ROBOT_TYPE_KUKA_IIWA | 20 |  |










<a name="robot_v1_robot_io_catalog-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/robot_io_catalog.proto





<a name="robot-v1-RobotIORegisterKind"></a>

### RobotIORegisterKind
RobotIORegisterKind identifies an I/O family that a robot adapter can expose
as a configured, named signal. Direction follows controller terminology.

| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_IO_REGISTER_KIND_UNSPECIFIED | 0 |  |
| ROBOT_IO_REGISTER_KIND_DIGITAL_INPUT | 1 |  |
| ROBOT_IO_REGISTER_KIND_DIGITAL_OUTPUT | 2 |  |
| ROBOT_IO_REGISTER_KIND_ANALOG_INPUT | 3 |  |
| ROBOT_IO_REGISTER_KIND_ANALOG_OUTPUT | 4 |  |
| ROBOT_IO_REGISTER_KIND_INPUT_BIT_REGISTER | 10 |  |
| ROBOT_IO_REGISTER_KIND_INPUT_INT32_REGISTER | 11 |  |
| ROBOT_IO_REGISTER_KIND_INPUT_DOUBLE_REGISTER | 12 |  |
| ROBOT_IO_REGISTER_KIND_OUTPUT_BIT_REGISTER | 20 |  |
| ROBOT_IO_REGISTER_KIND_OUTPUT_INT32_REGISTER | 21 |  |
| ROBOT_IO_REGISTER_KIND_OUTPUT_DOUBLE_REGISTER | 22 |  |










<a name="resources_v1_robot_adapter_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/robot_adapter_definition.proto



<a name="resources-v1-RobotAdapterDefinition"></a>

### RobotAdapterDefinition
RobotAdapterDefinition describes the capabilities supplied by one adapter
implementation independently of any connected robot instance.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| adapter_type | [string](#string) |  | Stable implementation name reported by the adapter, e.g. &#34;ur.rtde-dashboard&#34;. |
| supported_robot_types | [RobotType](#resources-v1-RobotType) | repeated |  |
| commands | [robot.v1.RobotAdapterCommandCapability](#robot-v1-RobotAdapterCommandCapability) | repeated |  |
| telemetry | [robot.v1.RobotAdapterTelemetryCapability](#robot-v1-RobotAdapterTelemetryCapability) | repeated |  |
| plans | [robot.v1.RobotAdapterPlanCapability](#robot-v1-RobotAdapterPlanCapability) | repeated | Plans of the robot&#39;s next motion that the adapter publishes. |
| configurable_io_register_kinds | [robot.v1.RobotIORegisterKind](#robot-v1-RobotIORegisterKind) | repeated | I/O register families that an adapter configuration may expose as named signals. |
| status | [common.v1.CatalogStatus](#common-v1-CatalogStatus) |  | How far the definition can be relied on (cobotar/protocol#40), e.g. EXPERIMENTAL while no adapter implements it yet. |
| status_issue | [string](#string) |  | The issue that keeps the definition from ACTIVE, e.g. &#34;cobotar/Authoring#5&#34;: required unless the status is ACTIVE. |






<a name="resources-v1-RobotAdapterDefinitions"></a>

### RobotAdapterDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [RobotAdapterDefinition](#resources-v1-RobotAdapterDefinition) | repeated |  |















<a name="resources_v1_robot_instance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/robot_instance.proto



<a name="resources-v1-RobotInstance"></a>

### RobotInstance



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| robot_definition_id | [string](#string) |  |  |
| serial_number | [string](#string) |  |  |
| mounted_tool_instance_id | [string](#string) |  | The tool instance currently mounted on the robot, if any. |
| available_tool_instance_ids | [string](#string) | repeated | Tool instances available to this robot in the cell/tool dock/tool magazine. |
| supports_tool_change | [bool](#bool) |  | Whether this robot instance can dynamically change between available tools. |
| is_simulated | [bool](#bool) |  |  |
| status | [common.v1.ResourceStatus](#common-v1-ResourceStatus) |  |  |






<a name="resources-v1-RobotInstances"></a>

### RobotInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [RobotInstance](#resources-v1-RobotInstance) | repeated |  |















<a name="resources_v1_station_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/station_definition.proto



<a name="resources-v1-StationDefinition"></a>

### StationDefinition
StationDefinition describes a concrete execution point inside a cell or line.

A station is the most specific location where work is typically loaded,
queued, executed, and tracked at runtime. Stations are therefore the primary
target for task/resource matching in loader/planner logic.

Typical station responsibilities:
- host concrete task execution
- own station-local tools, containers, robots, markers, and frame
- expose operational state such as OPEN/BUSY/CLOSED/BLOCKED
- optionally allow queueing when already occupied

Static resources such as tools, assets, robots, and markers are owned by
the workspace (station/cell) rather than the instance itself.
This makes workspace composition explicit and avoids duplicating placement
ownership across both the resource instance and the workspace.

Dynamic resources such as workers, containers, and part instances own their
current location because they move independently through the system.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| type | [StationType](#resources-v1-StationType) |  | Broad station classification, e.g. manual, automatic, or hybrid. |
| status | [StationStatus](#resources-v1-StationStatus) |  | Current operational availability used by loaders, planners, and UIs. |
| max_concurrent_processes | [int32](#int32) |  | Maximum number of active (READY or IN_PROGRESS) ProcessRuns this station should host concurrently. Queued runs don&#39;t count. 0 means unlimited. |
| allow_queued_process | [bool](#bool) |  | If true, loaders may create queued ProcessRuns when the station is BUSY. |
| tools | [ToolPlacement](#resources-v1-ToolPlacement) | repeated | Station-local tools mounted, parked, or otherwise directly available here. |
| robots | [RobotPlacement](#resources-v1-RobotPlacement) | repeated | Robots directly assigned to or executing within this station. |
| assets | [AssetPlacement](#resources-v1-AssetPlacement) | repeated | Station-local assets such as cameras, HMIs, feeders, or sensors. |
| markers | [MarkerPlacement](#resources-v1-MarkerPlacement) | repeated | Markers used specifically at this station for localization, AR anchoring, or identification. |
| frame | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | Station-local reference frame used for runtime bindings, AR anchoring, and execution geometry. |
| revision | [uint64](#uint64) |  | Revision of the station, set by the backend: it increases with every change. An update has to carry the revision of the station it was based on, and is refused if the station changed since, so no edit is lost silently. Ignored on create (cobotar/Authoring#67). |






<a name="resources-v1-StationDefinitions"></a>

### StationDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [StationDefinition](#resources-v1-StationDefinition) | repeated |  |








<a name="resources-v1-StationStatus"></a>

### StationStatus
StationStatus describes whether a station can currently accept or execute work.

This is an operational/runtime-oriented state used by loaders, planners,
dispatchers, and UIs when deciding whether a ProcessRun can be started here.

Status should be interpreted as:
- OPEN    -&gt; can accept new work now
- BUSY    -&gt; currently occupied; may still allow queueing
- CLOSED  -&gt; intentionally unavailable for new work
- BLOCKED -&gt; unavailable due to a fault, interlock, maintenance lock, or
             other condition that should prevent execution

A station may also expose capacity constraints through
max_concurrent_processes, which is separate from this status field.

When max_concurrent_processes is greater than 0, the backend sets OPEN and
BUSY from the number of active runs in this station. Otherwise OPEN and BUSY
are set by hand. CLOSED and BLOCKED are always set by hand.

| Name | Number | Description |
| ---- | ------ | ----------- |
| STATION_STATUS_UNSPECIFIED | 0 |  |
| STATION_STATUS_OPEN | 1 | Station can accept new work now. |
| STATION_STATUS_BUSY | 2 | Station is currently occupied by one or more active runs. Depending on loader policy and allow_queued_process, new runs may be queued. |
| STATION_STATUS_CLOSED | 3 | Station is intentionally unavailable for loading or running work. |
| STATION_STATUS_BLOCKED | 4 | Station is temporarily unavailable due to fault, safety interlock, maintenance state, missing prerequisite, or similar blocking condition. |



<a name="resources-v1-StationType"></a>

### StationType


| Name | Number | Description |
| ---- | ------ | ----------- |
| STATION_TYPE_UNSPECIFIED | 0 |  |
| STATION_TYPE_STORAGE | 1 |  |
| STATION_TYPE_MANUAL_STATION | 2 |  |
| STATION_TYPE_AUTOMATIC_STATION | 3 |  |
| STATION_TYPE_HYBRID_STATION | 4 |  |










<a name="resources_v1_tool_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/tool_definition.proto



<a name="resources-v1-ToolDefinition"></a>

### ToolDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [ToolType](#resources-v1-ToolType) |  |  |
| actor_kind | [common.v1.ActorKind](#common-v1-ActorKind) |  | The kind of actor that uses the tool: a human&#39;s hand tool, a robot&#39;s end effector, or HYBRID for both. A tool fills a task&#39;s tool requirement only for an actor of its kind; UNSPECIFIED fits any actor. |
| roles | [capability.v1.ToolRole](#capability-v1-ToolRole) | repeated |  |
| properties | [capability.v1.ToolProperty](#capability-v1-ToolProperty) | repeated |  |
| capability_profile | [capability.v1.CapabilityProfile](#capability-v1-CapabilityProfile) |  |  |
| model_id | [string](#string) |  |  |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |






<a name="resources-v1-ToolDefinitions"></a>

### ToolDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ToolDefinition](#resources-v1-ToolDefinition) | repeated |  |








<a name="resources-v1-ToolType"></a>

### ToolType


| Name | Number | Description |
| ---- | ------ | ----------- |
| TOOL_TYPE_UNSPECIFIED | 0 |  |
| TOOL_TYPE_FASTENING | 1 |  |
| TOOL_TYPE_GRIPPING | 2 |  |
| TOOL_TYPE_CUTTING | 3 |  |
| TOOL_TYPE_MEASURING | 4 |  |
| TOOL_TYPE_POSITIONING | 5 |  |
| TOOL_TYPE_DISPENSING | 6 |  |
| TOOL_TYPE_INSPECTION | 7 |  |
| TOOL_TYPE_SAFETY | 8 |  |
| TOOL_TYPE_ELECTRONICS | 9 |  |
| TOOL_TYPE_FIXTURE_ACCESSORY | 10 |  |
| TOOL_TYPE_SHAPING | 11 |  |
| TOOL_TYPE_TURNING | 12 |  |
| TOOL_TYPE_STRIKING | 13 |  |
| TOOL_TYPE_MARKING | 14 |  |
| TOOL_TYPE_FINISHING | 15 |  |
| TOOL_TYPE_ABRASIVE | 16 |  |
| TOOL_TYPE_CLEANING | 17 |  |










<a name="resources_v1_tool_instance-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/tool_instance.proto



<a name="resources-v1-ToolInstance"></a>

### ToolInstance



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| tool_definition_id | [string](#string) |  |  |
| serial_number | [string](#string) |  |  |
| status | [common.v1.ResourceStatus](#common-v1-ResourceStatus) |  |  |
| calibrated | [bool](#bool) |  |  |
| calibration_valid_until | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |






<a name="resources-v1-ToolInstances"></a>

### ToolInstances



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ToolInstance](#resources-v1-ToolInstance) | repeated |  |















<a name="resources_v1_worker_definition-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## resources/v1/worker_definition.proto



<a name="resources-v1-WorkerDefinition"></a>

### WorkerDefinition



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| disabled | [bool](#bool) |  | If disabled, the worker can&#39;t be selected |
| employee_id | [string](#string) |  |  |
| ar_edit_permission | [EditPermission](#resources-v1-EditPermission) |  | Authorization level for editing authored AR/property settings. |
| external_references | [common.v1.ExternalReference](#common-v1-ExternalReference) | repeated |  |
| height | [int32](#int32) |  | Approximate worker height in centimeters. 0 if not defined. |
| arms_length | [int32](#int32) |  | Approximate comfortable arm reach in centimeters. 0 if not defined. |
| handedness | [Handedness](#resources-v1-Handedness) |  | Physical handedness; use preferred_interaction_side first for layout decisions. |
| role | [WorkerRole](#resources-v1-WorkerRole) |  | Operational role used to select relevant views, workflows, and defaults. |
| preferred_interaction_side | [InteractionSide](#resources-v1-InteractionSide) |  | Preferred side for AR controls, prompts, and robot approach. |
| text_size_preference | [TextSizePreference](#resources-v1-TextSizePreference) |  | Preferred AR text scale bucket. |
| personal_space_radius | [int32](#int32) |  | Preferred minimum robot distance from the worker in centimeters. 0 if not defined. |
| handoff_height_preference | [int32](#int32) |  | Preferred object handoff height in centimeters from the floor. 0 if not defined. |
| handoff_side_preference | [InteractionSide](#resources-v1-InteractionSide) |  | Preferred side for robot-to-worker object handoffs. |






<a name="resources-v1-WorkerDefinitions"></a>

### WorkerDefinitions



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [WorkerDefinition](#resources-v1-WorkerDefinition) | repeated |  |








<a name="resources-v1-EditPermission"></a>

### EditPermission


| Name | Number | Description |
| ---- | ------ | ----------- |
| EDIT_PERMISSION_UNSPECIFIED | 0 | Edit permissions intentionally mirror common.v1.PropertyPermission levels. They describe which authored AR/property settings a worker may edit.

Unspecified: can&#39;t edit any properties |
| EDIT_PERMISSION_BASIC | 1 | Basic: can edit {basic} properties |
| EDIT_PERMISSION_COSMETIC | 2 | Cosmetic: can edit {basic, cosmetic} properties |
| EDIT_PERMISSION_FULL | 3 | Full: can edit all editable properties |



<a name="resources-v1-Handedness"></a>

### Handedness
Handedness is a physical/operator trait and should only be used as a
fallback when no explicit interaction-side preference is available.

| Name | Number | Description |
| ---- | ------ | ----------- |
| HANDEDNESS_UNSPECIFIED | 0 |  |
| HANDEDNESS_LEFT_HAND | 1 |  |
| HANDEDNESS_RIGHT_HAND | 2 |  |



<a name="resources-v1-InteractionSide"></a>

### InteractionSide
InteractionSide describes the side from which the worker prefers interaction.

This is a preference for UI placement, robot approach, and handoff planning.
It may differ from handedness because of station layout, task constraints,
temporary injury, or personal preference.

| Name | Number | Description |
| ---- | ------ | ----------- |
| INTERACTION_SIDE_UNSPECIFIED | 0 |  |
| INTERACTION_SIDE_LEFT | 1 |  |
| INTERACTION_SIDE_RIGHT | 2 |  |
| INTERACTION_SIDE_FRONT | 3 |  |
| INTERACTION_SIDE_NO_PREFERENCE | 4 |  |



<a name="resources-v1-TextSizePreference"></a>

### TextSizePreference
TextSizePreference is intentionally coarse.

AR clients should map these values to device- and application-specific font
scales instead of treating them as raw pixel sizes.

| Name | Number | Description |
| ---- | ------ | ----------- |
| TEXT_SIZE_PREFERENCE_UNSPECIFIED | 0 |  |
| TEXT_SIZE_PREFERENCE_NORMAL | 1 |  |
| TEXT_SIZE_PREFERENCE_LARGE | 2 |  |



<a name="resources-v1-WorkerRole"></a>

### WorkerRole
WorkerRole describes the worker&#39;s operational role.

Role should be used to select relevant views, workflows, and default
capabilities. Authorization for editing properties is still controlled by
ar_edit_permission.

| Name | Number | Description |
| ---- | ------ | ----------- |
| WORKER_ROLE_UNSPECIFIED | 0 |  |
| WORKER_ROLE_OPERATOR | 1 |  |
| WORKER_ROLE_SUPERVISOR | 2 |  |
| WORKER_ROLE_TECHNICIAN | 3 |  |
| WORKER_ROLE_ENGINEER | 4 |  |
| WORKER_ROLE_ADMIN | 5 |  |










<a name="robot_v1_end_effector-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/end_effector.proto



<a name="robot-v1-EndEffectorStateMessage"></a>

### EndEffectorStateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| live | [bool](#bool) |  |  |
| state | [string](#string) |  |  |















<a name="robot_v1_jointstate-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/jointstate.proto



<a name="robot-v1-JointStateMessage"></a>

### JointStateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| live | [bool](#bool) |  |  |
| position | [double](#double) | repeated |  |
| velocity | [double](#double) | repeated |  |















<a name="robot_v1_path-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/path.proto



<a name="robot-v1-PathMessage"></a>

### PathMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| robot_id | [string](#string) |  |  |
| points | [geometry.v1.Point](#geometry-v1-Point) | repeated |  |















<a name="robot_v1_popup-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/popup.proto



<a name="robot-v1-RobotHidePopupRequest"></a>

### RobotHidePopupRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |






<a name="robot-v1-RobotShowPopupRequest"></a>

### RobotShowPopupRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| text | [string](#string) |  |  |















<a name="robot_v1_program_state-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/program_state.proto



<a name="robot-v1-ProgramStateMessage"></a>

### ProgramStateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| state_code | [ProgramState](#robot-v1-ProgramState) |  |  |
| state | [string](#string) |  |  |
| program_file | [string](#string) |  |  |








<a name="robot-v1-ProgramState"></a>

### ProgramState


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROGRAM_STATE_UNSPECIFIED | 0 |  |
| PROGRAM_STATE_PLAY | 1 |  |
| PROGRAM_STATE_PAUSE | 2 |  |
| PROGRAM_STATE_STOP | 3 |  |










<a name="robot_v1_program_state_request-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/program_state_request.proto



<a name="robot-v1-AcknowledgeRobot"></a>

### AcknowledgeRobot



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |






<a name="robot-v1-ProgramStateRequest"></a>

### ProgramStateRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| state | [ProgramState](#robot-v1-ProgramState) |  |  |






<a name="robot-v1-RobotFreeDriveRequest"></a>

### RobotFreeDriveRequest
RobotFreeDriveRequest starts (enabled) or stops free drive, on
command.robot_instance.free_drive.{robot_instance_id}. Both are idempotent.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| enabled | [bool](#bool) |  |  |















<a name="robot_v1_robot_controller_status-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/robot_controller_status.proto



<a name="robot-v1-RobotControllerStatusMessage"></a>

### RobotControllerStatusMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| control_authority | [RobotControlAuthority](#robot-v1-RobotControlAuthority) |  |  |
| robot_mode | [RobotMode](#robot-v1-RobotMode) |  |  |
| safety_status | [RobotSafetyStatus](#robot-v1-RobotSafetyStatus) |  |  |
| operational_mode | [RobotOperationalMode](#robot-v1-RobotOperationalMode) |  |  |
| program_state | [ProgramState](#robot-v1-ProgramState) |  |  |
| loaded_program | [string](#string) | optional |  |
| observed_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |








<a name="robot-v1-RobotControlAuthority"></a>

### RobotControlAuthority


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_CONTROL_AUTHORITY_UNSPECIFIED | 0 |  |
| ROBOT_CONTROL_AUTHORITY_LOCAL | 1 |  |
| ROBOT_CONTROL_AUTHORITY_REMOTE | 2 |  |



<a name="robot-v1-RobotMode"></a>

### RobotMode


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_MODE_UNSPECIFIED | 0 |  |
| ROBOT_MODE_NO_CONTROLLER | 1 |  |
| ROBOT_MODE_DISCONNECTED | 2 |  |
| ROBOT_MODE_CONFIRM_SAFETY | 3 |  |
| ROBOT_MODE_BOOTING | 4 |  |
| ROBOT_MODE_POWER_OFF | 5 |  |
| ROBOT_MODE_POWER_ON | 6 |  |
| ROBOT_MODE_IDLE | 7 |  |
| ROBOT_MODE_BACKDIVE | 8 |  |
| ROBOT_MODE_RUNNING | 9 |  |



<a name="robot-v1-RobotOperationalMode"></a>

### RobotOperationalMode


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_OPERATIONAL_MODE_UNSPECIFIED | 0 |  |
| ROBOT_OPERATIONAL_MODE_NONE | 1 |  |
| ROBOT_OPERATIONAL_MODE_MANUAL | 2 |  |
| ROBOT_OPERATIONAL_MODE_AUTOMATIC | 3 |  |



<a name="robot-v1-RobotSafetyStatus"></a>

### RobotSafetyStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_SAFETY_STATUS_UNSPECIFIED | 0 |  |
| ROBOT_SAFETY_STATUS_NORMAL | 1 |  |
| ROBOT_SAFETY_STATUS_REDUCED | 2 |  |
| ROBOT_SAFETY_STATUS_PROTECTIVE_STOP | 3 |  |
| ROBOT_SAFETY_STATUS_RECOVERY | 4 |  |
| ROBOT_SAFETY_STATUS_SAFEGUARD_STOP | 5 |  |
| ROBOT_SAFETY_STATUS_SYSTEM_EMERGENCY_STOP | 6 |  |
| ROBOT_SAFETY_STATUS_ROBOT_EMERGENCY_STOP | 7 |  |
| ROBOT_SAFETY_STATUS_VIOLATION | 8 |  |
| ROBOT_SAFETY_STATUS_FAULT | 9 |  |










<a name="robot_v1_robot_io-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/robot_io.proto



<a name="robot-v1-RobotIOCommand"></a>

### RobotIOCommand
One or more signal updates to apply in the same RTDE input frame.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| writes | [RobotIOSignalValue](#robot-v1-RobotIOSignalValue) | repeated |  |






<a name="robot-v1-RobotIOSignalValue"></a>

### RobotIOSignalValue



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| signal_id | [string](#string) |  | Stable public identity, e.g. &#34;cycle_started&#34;. This is deliberately not the RTDE register name. |
| bool_value | [bool](#bool) | optional |  |
| int_value | [sint32](#sint32) | optional |  |
| double_value | [double](#double) | optional |  |






<a name="robot-v1-RobotIOState"></a>

### RobotIOState
Complete snapshot of the configured readable signals.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| values | [RobotIOSignalValue](#robot-v1-RobotIOSignalValue) | repeated |  |
| observed_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Time the RTDE output frame was received. |















<a name="robot_v1_robot_state-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/robot_state.proto



<a name="robot-v1-RobotStateMessage"></a>

### RobotStateMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| state_code | [RobotState](#robot-v1-RobotState) |  |  |
| state | [string](#string) |  |  |
| target_speed | [double](#double) |  |  |
| actual_speed | [double](#double) |  |  |








<a name="robot-v1-RobotState"></a>

### RobotState


| Name | Number | Description |
| ---- | ------ | ----------- |
| ROBOT_STATE_UNSPECIFIED | 0 |  |
| ROBOT_STATE_STOPPING | 1 |  |
| ROBOT_STATE_STOPPED | 2 |  |
| ROBOT_STATE_PLAYING | 3 |  |
| ROBOT_STATE_PAUSING | 4 |  |
| ROBOT_STATE_PAUSED | 5 |  |
| ROBOT_STATE_RESUMING | 6 |  |










<a name="robot_v1_robot_visibility-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/robot_visibility.proto



<a name="robot-v1-RobotVisibilityMessage"></a>

### RobotVisibilityMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| base_visible | [bool](#bool) |  |  |
| upper_arm_visible | [bool](#bool) |  |  |
| forearm_visible | [bool](#bool) |  |  |
| wrist_visible | [bool](#bool) |  |  |
| end_effector_visible | [bool](#bool) |  |  |
| tcp_visible | [bool](#bool) |  |  |















<a name="robot_v1_tcp-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/tcp.proto



<a name="robot-v1-TcpMessage"></a>

### TcpMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| robot_id | [string](#string) |  |  |
| position | [geometry.v1.Point](#geometry-v1-Point) |  |  |
| orientation | [geometry.v1.Quad](#geometry-v1-Quad) |  |  |















<a name="robot_v1_waypoints-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## robot/v1/waypoints.proto



<a name="robot-v1-WaypointMessage"></a>

### WaypointMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| name | [string](#string) |  |  |
| point | [geometry.v1.Point](#geometry-v1-Point) |  |  |






<a name="robot-v1-WaypointsMessage"></a>

### WaypointsMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| robot_id | [string](#string) |  |  |
| frame_id | [string](#string) |  |  |
| highlight_idx | [int32](#int32) |  |  |
| waypoints | [WaypointMessage](#robot-v1-WaypointMessage) | repeated |  |















<a name="runtime_v1_actor_assignment-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/actor_assignment.proto



<a name="runtime-v1-ActorAssignment"></a>

### ActorAssignment



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| process_run_id | [string](#string) |  |  |
| sequence_run_id | [string](#string) |  |  |
| task_run_id | [string](#string) |  |  |
| assigned_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| released_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |






<a name="runtime-v1-ActorAssignments"></a>

### ActorAssignments



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ActorAssignment](#runtime-v1-ActorAssignment) | repeated |  |






<a name="runtime-v1-TaskActorAssignmentStatus"></a>

### TaskActorAssignmentStatus



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| state | [TaskActorAssignmentState](#runtime-v1-TaskActorAssignmentState) |  | Current result of actor-assignment resolution. |
| reason | [TaskActorAssignmentReason](#runtime-v1-TaskActorAssignmentReason) |  | Present when the assignment is blocked. Normally unspecified for a currently valid assignment. |
| affected_actor | [common.v1.ActorRef](#common-v1-ActorRef) |  | Actor related to the blocking condition, when there is one. |
| message | [string](#string) |  | Additional diagnostic information intended for operators and logs. |
| evaluated_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Time at which the current assignment resolution was calculated. |








<a name="runtime-v1-TaskActorAssignmentReason"></a>

### TaskActorAssignmentReason


| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_ACTOR_ASSIGNMENT_REASON_UNSPECIFIED | 0 |  |
| TASK_ACTOR_ASSIGNMENT_REASON_ACTOR_UNAVAILABLE | 1 | The previously assigned actor became unavailable. |
| TASK_ACTOR_ASSIGNMENT_REASON_NO_CAPABLE_ACTOR_AVAILABLE | 2 | No currently available actor satisfies the task requirements. |
| TASK_ACTOR_ASSIGNMENT_REASON_REASSIGNMENT_NOT_ALLOWED | 3 | The task definition or execution state does not permit reassignment. |
| TASK_ACTOR_ASSIGNMENT_REASON_HANDOVER_REQUIRED | 4 | Reassignment requires an explicit handover or operator decision. |



<a name="runtime-v1-TaskActorAssignmentState"></a>

### TaskActorAssignmentState


| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_ACTOR_ASSIGNMENT_STATE_UNSPECIFIED | 0 | Assignment has not yet been evaluated. |
| TASK_ACTOR_ASSIGNMENT_STATE_UNASSIGNED | 1 | The task currently has no assigned actor but is not known to be blocked. |
| TASK_ACTOR_ASSIGNMENT_STATE_ASSIGNED | 2 | The task has a currently valid assigned actor. |
| TASK_ACTOR_ASSIGNMENT_STATE_BLOCKED | 3 | Assignment was evaluated, but no currently available capable actor exists. |










<a name="runtime_v1_actor_availability-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/actor_availability.proto



<a name="runtime-v1-ActorAvailabilities"></a>

### ActorAvailabilities



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ActorAvailability](#runtime-v1-ActorAvailability) | repeated |  |






<a name="runtime-v1-ActorAvailability"></a>

### ActorAvailability
ActorAvailability is the current resolved runtime availability projection
for one human or robot actor.

It contains operational state rather than authored actor information.
Availability changes should produce update events so active ProcessRuns can
re-evaluate affected task assignments.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  | Stable identifier of this availability entity.

There should normally be exactly one ActorAvailability entity for each ActorRef. The service should enforce that uniqueness. |
| name | [string](#string) |  | Optional human-readable name for administration and diagnostics.

This is display metadata for the availability entity and is not the canonical name of the referenced actor. |
| icon | [string](#string) |  | Optional icon used when presenting this availability entity.

This is display metadata and should not replace the referenced actor&#39;s canonical icon. |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  | The human or robot actor whose current availability is represented. |
| status | [ActorAvailabilityStatus](#runtime-v1-ActorAvailabilityStatus) |  | The actor&#39;s currently resolved availability for new task assignments. |
| location | [ActorLocation](#runtime-v1-ActorLocation) |  | The actor&#39;s most recently known operational scope.

An absent location means that the actor&#39;s location is unknown; it must not imply that the actor is globally available. |
| source | [ActorAvailabilitySource](#runtime-v1-ActorAvailabilitySource) |  | The primary source that determined the current resolved status. |
| reason | [string](#string) |  | Optional explanation for the current status, such as &#34;signed_out&#34;, &#34;off_shift&#34;, &#34;device_offline&#34;, or &#34;robot_fault&#34;. |
| observed_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Time at which the underlying availability observation was made.

This may differ from the time at which this entity was persisted. |
| valid_until | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Optional time after which this availability must no longer be trusted.

Once expired, the resolver should normally treat the actor&#39;s availability as UNKNOWN until a newer observation is received. |
| revision | [uint64](#uint64) |  | Service-managed monotonic revision of this resolved availability.

Consumers can use this to reject duplicate or out-of-order updates. |






<a name="runtime-v1-ActorLocation"></a>

### ActorLocation
ActorLocation identifies the actor&#39;s currently known operational scope.

Only the most specific known scope should normally be supplied. Parent
scopes can be resolved through the station/cell/line hierarchy.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| line_id | [string](#string) |  | The actor is known to be operating somewhere within this line. |
| cell_id | [string](#string) |  | The actor is known to be operating somewhere within this cell. |
| station_id | [string](#string) |  | The actor is known to be operating at this station. |








<a name="runtime-v1-ActorAvailabilitySource"></a>

### ActorAvailabilitySource
ActorAvailabilitySource identifies the primary source that determined the
current resolved availability state.

| Name | Number | Description |
| ---- | ------ | ----------- |
| ACTOR_AVAILABILITY_SOURCE_UNSPECIFIED | 0 | The source of the current availability state is not known. |
| ACTOR_AVAILABILITY_SOURCE_MANUAL | 1 | The availability was explicitly reported by the actor or entered manually by an operator. |
| ACTOR_AVAILABILITY_SOURCE_DEVICE | 2 | The availability was inferred from an equipped device, such as an active AR headset or mobile device. |
| ACTOR_AVAILABILITY_SOURCE_SCHEDULE | 3 | The availability was derived from a work schedule, shift, or planned attendance period. |
| ACTOR_AVAILABILITY_SOURCE_SYSTEM | 4 | The availability was derived automatically by a backend service, controller, heartbeat monitor, or other system process. |
| ACTOR_AVAILABILITY_SOURCE_SUPERVISOR | 5 | The availability was explicitly set or overridden by a supervisor. |



<a name="runtime-v1-ActorAvailabilityStatus"></a>

### ActorAvailabilityStatus
ActorAvailabilityStatus describes whether an actor can currently be
considered for new task assignments.

| Name | Number | Description |
| ---- | ------ | ----------- |
| ACTOR_AVAILABILITY_STATUS_UNSPECIFIED | 0 | No status was supplied. Services should normally resolve this to UNKNOWN rather than treating the actor as available. |
| ACTOR_AVAILABILITY_STATUS_AVAILABLE | 1 | The actor is currently eligible to receive new task assignments, subject to task-specific capability, location, and resource requirements. |
| ACTOR_AVAILABILITY_STATUS_UNAVAILABLE | 2 | The actor is explicitly known not to be available for new task assignments. |
| ACTOR_AVAILABILITY_STATUS_UNKNOWN | 3 | The actor&#39;s current availability cannot be determined from the available observations. UNKNOWN must not be treated as AVAILABLE automatically. |










<a name="runtime_v1_actor_availability_requests-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/actor_availability_requests.proto



<a name="runtime-v1-ActorAvailabilityOverrideClearRequest"></a>

### ActorAvailabilityOverrideClearRequest
Removes an active manual or supervisor override and causes availability to
be resolved again from remaining observations.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| actor_availability_id | [string](#string) |  | Availability entity whose override should be removed. |
| expected_revision | [uint64](#uint64) |  | Revision the caller expects to update. |






<a name="runtime-v1-ActorAvailabilityOverrideRequest"></a>

### ActorAvailabilityOverrideRequest
Applies an explicit availability override.

Overrides take precedence over inferred device, schedule, and system
observations until cleared or expired.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| actor_availability_id | [string](#string) |  | Availability entity to override. |
| status | [ActorAvailabilityStatus](#runtime-v1-ActorAvailabilityStatus) |  | Availability state imposed by the override. |
| reason | [string](#string) |  | Optional human-readable explanation for the override. |
| valid_until | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Optional expiration time. An absent value means the override remains in effect until explicitly cleared. |
| expected_revision | [uint64](#uint64) |  | Revision the caller expects to update. The request should fail if the current projection has another revision. |






<a name="runtime-v1-ActorAvailabilityReportRequest"></a>

### ActorAvailabilityReportRequest
Reports a new availability or location observation for an actor.

The service resolves this observation together with other observations and
updates the managed ActorAvailability projection. Reporting an observation
does not guarantee that it becomes the resolved state.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  | Actor to which the observation applies. |
| status | [ActorAvailabilityStatus](#runtime-v1-ActorAvailabilityStatus) | optional | Observed availability, if the reporter can determine it. |
| location | [ActorLocation](#runtime-v1-ActorLocation) |  | Observed operational location, if known.

External robot-location reports should normally be rejected because robot placement is owned by StationDefinition or CellDefinition. |
| source | [ActorAvailabilitySource](#runtime-v1-ActorAvailabilitySource) |  | Origin of this observation.

The backend should validate that the caller is authorized to report using the selected source. |
| reason | [string](#string) |  | Optional explanation accompanying the observation. |
| observed_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Time at which the observation was made. |
| valid_until | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | Optional time after which the observation should no longer be considered. |















<a name="runtime_v1_execution_evidence-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/execution_evidence.proto



<a name="runtime-v1-EvidenceFact"></a>

### EvidenceFact
EvidenceFact stores a flexible key/value fact recorded during execution.
Use this for measurements, classifications, result details, operator notes,
and other structured runtime output.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [string](#string) |  |  |
| unit | [string](#string) |  |  |






<a name="runtime-v1-ExecutionEvidence"></a>

### ExecutionEvidence
ExecutionEvidence records runtime facts produced during task execution.

It is task-run-centric and primarily supports traceability, validation,
analytics, and downstream aggregation into actor skill state.

The normalized fields such as actor, skill_id, and success are optional but
strongly recommended when known, because they make later aggregation much
simpler and more robust than parsing facts alone.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| task_run_id | [string](#string) |  |  |
| source | [string](#string) |  | tool, vision, operator, robot driver, etc. |
| recorded_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| facts | [EvidenceFact](#runtime-v1-EvidenceFact) | repeated |  |
| blob_uri | [string](#string) |  | Optional external payload such as image, log, trace, or report. |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  | Optional actor who produced or is primarily associated with this evidence. |
| skill_id | [string](#string) |  | Optional skill primarily exercised or validated by this evidence. |
| success | [bool](#bool) |  | normalized success signal when known |






<a name="runtime-v1-ExecutionEvidences"></a>

### ExecutionEvidences



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ExecutionEvidence](#runtime-v1-ExecutionEvidence) | repeated |  |















<a name="runtime_v1_process_run-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/process_run.proto



<a name="runtime-v1-ProcessRun"></a>

### ProcessRun
ProcessRun is a concrete runtime instantiation of a ProcessRecipe.

Feasibility is evaluated against a concrete line/cell/station context when
the run is created. Runtime conditions may subsequently change, causing
individual tasks to be reassigned, blocked, or suspended.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| process_recipe_id | [string](#string) |  |  |
| order_id | [string](#string) |  |  |
| station_id | [string](#string) |  |  |
| cell_id | [string](#string) |  |  |
| line_id | [string](#string) |  |  |
| frame | [geometry.v1.LocalizedPose](#geometry-v1-LocalizedPose) |  | The process-run origin (`&lt;process&gt;` in the recipe&#39;s local targets, cobotar/protocol#50): where the root frame of the recipe&#39;s product sits. - Omitted: the origin of the run&#39;s environment, its station or else its cell (a run without a fixture). - Anchored to `&lt;environment&gt;` (frame &#34;origin&#34;), or without an anchor: a pose relative to that origin, in the units and axes of station and cell placements. - Anchored to a container instance, with frame &#34;origin&#34; or one of its slot IDs: a pose relative to the container&#39;s origin or to that slot, in mm in the frame of the container&#39;s model (as resources.v1.ContainerSlotDefinition.pose). A slot&#39;s frame is where the product it holds sits, so the pose is usually the identity. |
| root_sequence_run_id | [string](#string) |  |  |
| sequence_run_ids | [string](#string) | repeated |  |
| task_run_ids | [string](#string) | repeated |  |
| state | [ProcessRunState](#runtime-v1-ProcessRunState) |  |  |
| initiated_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| ended_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| assignments | [ActorAssignment](#runtime-v1-ActorAssignment) | repeated | is assignment history; released records remain present with released_at populated. |
| variant_configuration | [variance.v1.VariantConfiguration](#variance-v1-VariantConfiguration) |  | The run&#39;s full variant configuration: the selected axes and the derived ones the backend resolved from them (cobotar/protocol#32). Set by the backend. |
| parameters | [RunParameter](#runtime-v1-RunParameter) | repeated |  |
| revision | [uint64](#uint64) |  | Revision used to prevent concurrent state changes and reassignments from overwriting one another. Starts at 1. |
| process_recipe_revision | [uint64](#uint64) |  | The revision of the recipe (process_recipe_id) the run was loaded with. Its sequence and task runs refer to the sequence and task definitions of that recipe revision (cobotar/protocol#19). Set by the backend. |
| part_definition_revisions | [ProcessRun.PartDefinitionRevisionsEntry](#runtime-v1-ProcessRun-PartDefinitionRevisionsEntry) | repeated | The revisions of the part definitions the run&#39;s tasks target, by part definition ID, as the run was loaded. Set by the backend. |
| named_variant_configuration_id | [string](#string) |  | The product&#39;s named configuration the run was loaded with, if the load named one (alone or with the select-at-load choices, whose options are in variant_configuration). Set by the backend. |






<a name="runtime-v1-ProcessRun-PartDefinitionRevisionsEntry"></a>

### ProcessRun.PartDefinitionRevisionsEntry



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [uint64](#uint64) |  |  |






<a name="runtime-v1-ProcessRuns"></a>

### ProcessRuns



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [ProcessRun](#runtime-v1-ProcessRun) | repeated |  |






<a name="runtime-v1-RunParameter"></a>

### RunParameter



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  | &#34;color&#34;, &#34;label_text&#34;, &#34;customer_name&#34; |
| value | [string](#string) |  |  |








<a name="runtime-v1-ProcessRunState"></a>

### ProcessRunState


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_RUN_STATE_UNSPECIFIED | 0 |  |
| PROCESS_RUN_STATE_QUEUED | 1 | Queued, can not be started yet |
| PROCESS_RUN_STATE_READY | 2 | Waiting to be started (ready) |
| PROCESS_RUN_STATE_IN_PROGRESS | 3 | In progress |
| PROCESS_RUN_STATE_DONE | 4 | Completed, all tasks are complete |
| PROCESS_RUN_STATE_ABORTED | 5 |  |










<a name="runtime_v1_runtime_restriction-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/runtime_restriction.proto



<a name="runtime-v1-RuntimeRestriction"></a>

### RuntimeRestriction
RuntimeRestriction describes an additional runtime condition that applies
to a task, typically due to actor capability state, policy evaluation,
resource limitations, or execution mode.

Restrictions may be actor-specific. This is important because a task may be:
- unrestricted for one candidate actor
- restricted for another
- infeasible for a third

During precheck / candidate evaluation, restrictions can be attached to
candidate actors. Once a task is assigned, the effective restrictions for
the assigned actor should be copied onto the TaskRun.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| type | [RestrictionType](#runtime-v1-RestrictionType) |  |  |
| reason | [string](#string) |  | Human-readable explanation shown in UI/logs. |
| source_skill_id | [string](#string) |  | Optional originating skill that caused the restriction. |
| source_policy_id | [string](#string) |  | Optional originating policy that caused the restriction. |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  | Optional actor this restriction applies to. If unset, the restriction is task-global rather than actor-specific. |








<a name="runtime-v1-RestrictionType"></a>

### RestrictionType


| Name | Number | Description |
| ---- | ------ | ----------- |
| RESTRICTION_TYPE_UNSPECIFIED | 0 |  |
| RESTRICTION_TYPE_REQUIRE_AR_GUIDANCE | 1 | The actor may perform the task only with AR guidance enabled. |
| RESTRICTION_TYPE_REQUIRE_MANUAL_CONFIRMATION | 2 | The task must be manually confirmed before completion. |
| RESTRICTION_TYPE_REQUIRE_SUPERVISOR_APPROVAL | 3 | The task requires supervisor approval before execution or completion. |
| RESTRICTION_TYPE_REQUIRE_SECOND_CHECK | 4 | The task requires an additional validation or second check. |
| RESTRICTION_TYPE_REQUIRE_VISION_VALIDATION | 5 | Vision-based validation must be used. |
| RESTRICTION_TYPE_REQUIRE_TOOL_FEEDBACK | 6 | Tool feedback must be used. |
| RESTRICTION_TYPE_REQUIRE_HUMAN_ACTOR | 7 | The task may only be executed by a human actor. |
| RESTRICTION_TYPE_REQUIRE_ROBOT_ACTOR | 8 | The task may only be executed by a robot actor. |










<a name="runtime_v1_process_requests-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/process_requests.proto



<a name="runtime-v1-CandidateActorEvaluation"></a>

### CandidateActorEvaluation



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| feasible | [bool](#bool) |  | Whether this actor is currently feasible for the task. |
| restrictions | [RuntimeRestriction](#runtime-v1-RuntimeRestriction) | repeated | Effective restrictions if this actor were assigned. |
| issues | [ProcessRunIssue](#runtime-v1-ProcessRunIssue) | repeated | Optional explanations or issues tied specifically to this actor. |
| tool | [TaskToolProvision](#runtime-v1-TaskToolProvision) |  | How this actor meets the task&#39;s tool requirement. Unset when the task has none, or the actor can&#39;t meet it. |






<a name="runtime-v1-ProcessLoadRequest"></a>

### ProcessLoadRequest
ProcessLoadRequest is used to instantiate a ProcessRecipe into a ProcessRun.

The loader should evaluate whether the recipe can be instantiated now within
the requested operational scope, using currently available actors, tools,
robots, containers, assets, and validation resources.

Target scope resolution:

- target_line_id is the top-level routing scope and is required.
- if target_cell_id is set, the loader must validate and use that cell.
- if target_station_id is set, the loader must validate and use that station.
- if cell/station are not set, the loader should choose the best feasible
  candidate within the selected line.

Occupancy handling:

- if a candidate station is BUSY and queue_if_occupied is true, the loader
  may create a queued ProcessRun.
- if queue_if_occupied is false, the loader should only queue when the chosen
  target explicitly allows queued processes.
- otherwise the load should fail with a blocking issue.

Thus the following must be evaluated:
- available robots (if any task requires or strongly prefers a robot, can that be satisfied?)
- available workers (if tasks requires only-human or need certain skills, can that be satisfied? Either check immediately or defer until operator is assigned. Perhaps assigned based on skills and availability? Check that: assigned worker exist, worker enabled, required skills present and valid)
- available tool instances (all ToolRequirements from all tasks, available ToolInstances is station/cell, tool status, calibration validity, required properties, minimum capability profile)
- valid calibration
- fixture availability/feasibility (recipe supported fixtures, available fixture instances, fixture status, product/recipe compatibility)
- safety mode / collaboration mode (check: recipe task collaboration modes, station/cell safety mode, whether simultaneous HRC is allowed, whether human-only or robot-only is possible right now)
- active faults / disabled resources
- asset / inspection feasibility (if validation required: vision, torque feedback, external QC, sensors --&gt; then verify those assets exist and are available.)


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| process_recipe_id | [string](#string) |  | Required recipe to instantiate. |
| target_line_id | [string](#string) |  | Required top-level routing scope. |
| target_cell_id | [string](#string) |  | Optional narrowing of the target scope. If set, the loader must validate and respect these targets. |
| target_station_id | [string](#string) |  |  |
| variant_configuration | [variance.v1.VariantConfiguration](#variance-v1-VariantConfiguration) |  | The selected axes only. The backend adds the derived axes and refuses (PROCESS_LOAD_FAILURE_INVALID_VARIANT_CONFIGURATION) a configuration that misses a selected axis, names an unknown axis or option, selects a derived axis, is excluded by its variant group, or for which a derived axis gets no option or several. |
| named_variant_configuration_id | [string](#string) |  | One of the product&#39;s named configurations, by ID, for a product without select-at-load groups; for one with them, the load is refused (PROCESS_LOAD_FAILURE_INVALID_VARIANT_CONFIGURATION) since their axes aren&#39;t chosen. |
| named_variant_choice | [variance.v1.NamedVariantChoice](#variance-v1-NamedVariantChoice) |  | One of the product&#39;s named configurations with the choices for the product&#39;s select-at-load groups (cobotar/protocol#35). The backend combines them and checks the result as a variant_configuration; it also refuses choices that select an axis outside the select-at-load groups. |
| dry_run | [bool](#bool) |  | true -&gt; perform precheck only false -&gt; perform precheck and instantiate ProcessRun if feasible |
| queue_if_occupied | [bool](#bool) |  | If true, the loader may create a queued ProcessRun when the preferred execution target is currently BUSY but otherwise feasible. |
| strategy | [ProcessLoadStrategy](#runtime-v1-ProcessLoadStrategy) |  | Optional execution preferences for the loader. |
| order_id | [string](#string) |  | Optional order/business reference to carry into the ProcessRun. |
| parameters | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated | Optional caller-provided parameters used during instantiation. |
| allocation_strategy | [AllocationStrategy](#runtime-v1-AllocationStrategy) |  |  |
| target_employee | [string](#string) |  |  |
| done_task_definition_ids | [string](#string) | repeated | Tasks of the recipe that are already done, so the run starts after them (cobotar/protocol#28): their task runs start DONE, and the runtime derives every other state from them as if they had been done in the run, e.g. the tasks that become ready, the branch an EXCLUSIVE sequence took and the sequences&#39; completed-task counts. A client that restarts an aborted run sends the tasks that were done in it; one that starts at a task sends the tasks before it. Empty means the run starts from the beginning.

The load is refused (PROCESS_LOAD_FAILURE_INVALID_DONE_TASKS) if a task isn&#39;t in the recipe or doesn&#39;t apply to the variant, if an ORDERED sequence would have a task done before one that comes earlier, or if an EXCLUSIVE sequence would have done tasks in more than one branch. |






<a name="runtime-v1-ProcessLoadResult"></a>

### ProcessLoadResult



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| status | [ProcessLoadStatus](#runtime-v1-ProcessLoadStatus) |  |  |
| precheck | [ProcessRunPrecheckResult](#runtime-v1-ProcessRunPrecheckResult) |  |  |
| process_run | [ProcessRun](#runtime-v1-ProcessRun) |  |  |






<a name="runtime-v1-ProcessRunIssue"></a>

### ProcessRunIssue



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| failure | [ProcessLoadFailure](#runtime-v1-ProcessLoadFailure) |  |  |
| message | [string](#string) |  |  |
| severity | [ProcessRunIssueSeverity](#runtime-v1-ProcessRunIssueSeverity) |  |  |
| process_recipe_id | [string](#string) |  | Scope |
| sequence_definition_id | [string](#string) |  |  |
| task_definition_id | [string](#string) |  |  |
| required_tool_role | [string](#string) |  | Related requirement/resource |
| required_skill_id | [string](#string) |  |  |
| fixture_definition_id | [string](#string) |  |  |
| cell_id | [string](#string) |  |  |
| station_id | [string](#string) |  |  |
| actor_id | [string](#string) |  |  |
| resource_id | [string](#string) |  | tool/robot/fixture/asset/part instance if known |
| remediation | [string](#string) |  | Optional remediation hint |
| importance | [RequirementImportance](#runtime-v1-RequirementImportance) |  |  |
| variant_axis_id | [string](#string) |  | The variant axis the issue is about, e.g. for an invalid variant configuration. |






<a name="runtime-v1-ProcessRunPrecheckResult"></a>

### ProcessRunPrecheckResult



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| ok | [bool](#bool) |  |  |
| issues | [ProcessRunIssue](#runtime-v1-ProcessRunIssue) | repeated |  |
| blocking_issue_count | [int32](#int32) |  | Optional summary counts for UI / fast filtering |
| warning_issue_count | [int32](#int32) |  |  |
| process_recipe_id | [string](#string) |  | What was checked |
| target_line_id | [string](#string) |  |  |
| task_feasibility | [TaskFeasibility](#runtime-v1-TaskFeasibility) | repeated | Optional: useful if precheck computes feasible assignments/resources |
| status | [ProcessRunPrecheckStatus](#runtime-v1-ProcessRunPrecheckStatus) |  | Optional overall status |






<a name="runtime-v1-TaskFeasibility"></a>

### TaskFeasibility



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| task_definition_id | [string](#string) |  |  |
| feasible | [bool](#bool) |  |  |
| candidate_actors | [common.v1.ActorRef](#common-v1-ActorRef) | repeated |  |
| candidate_robot_instance_ids | [string](#string) | repeated |  |
| candidate_tool_instance_ids | [string](#string) | repeated |  |
| candidate_container_instance_ids | [string](#string) | repeated |  |
| candidate_asset_instance_ids | [string](#string) | repeated |  |
| candidate_part_instance_ids | [string](#string) | repeated |  |
| issues | [ProcessRunIssue](#runtime-v1-ProcessRunIssue) | repeated |  |
| candidate_actor_evaluations | [CandidateActorEvaluation](#runtime-v1-CandidateActorEvaluation) | repeated |  |






<a name="runtime-v1-TaskToolProvision"></a>

### TaskToolProvision
TaskToolProvision says how an actor meets a task&#39;s tool requirement
(capability.v1.ToolRequirement): by itself, e.g. an operator positioning a
component by hand, or with one of the listed tool instances.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| by_actor | [bool](#bool) |  | The actor fills every role of the requirement itself, through the intrinsic tool roles of its skills, so no tool is needed. |
| tool_instance_ids | [string](#string) | repeated | The tool instances the actor can use, best first, e.g. the tool mounted on a robot before the ones it can change to. |








<a name="runtime-v1-AllocationStrategy"></a>

### AllocationStrategy


| Name | Number | Description |
| ---- | ------ | ----------- |
| ALLOCATION_STRATEGY_UNSPECIFIED | 0 |  |
| ALLOCATION_STRATEGY_STATIC | 1 |  |



<a name="runtime-v1-ProcessLoadFailure"></a>

### ProcessLoadFailure


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_LOAD_FAILURE_UNSPECIFIED | 0 |  |
| PROCESS_LOAD_FAILURE_PROCESS_RECIPE_NOT_FOUND | 2 | General failures |
| PROCESS_LOAD_FAILURE_PRODUCT_NOT_SUPPORTED | 3 |  |
| PROCESS_LOAD_FAILURE_RESOURCE_STATE_UNKNOWN | 4 |  |
| PROCESS_LOAD_FAILURE_INVALID_DONE_TASKS | 5 | ProcessLoadRequest.done_task_definition_ids can&#39;t be done before the run starts; the issue&#39;s task_definition_id names the offending task. |
| PROCESS_LOAD_FAILURE_INVALID_VARIANT_CONFIGURATION | 6 | The variant configuration or named configuration isn&#39;t valid for the recipe&#39;s product; the issue&#39;s variant_axis_id names the axis, if one is to blame, and its message says why. |
| PROCESS_LOAD_FAILURE_NO_COMPATIBLE_CONTAINER | 10 | Container related failures |
| PROCESS_LOAD_FAILURE_REQUIRED_SLOT_NOT_FOUND | 11 |  |
| PROCESS_LOAD_FAILURE_REQUIRED_SLOT_TYPE_NOT_FOUND | 12 |  |
| PROCESS_LOAD_FAILURE_MISSING_TOOL_ROLE | 20 | Tool related failures |
| PROCESS_LOAD_FAILURE_TOOL_NOT_CALIBRATED | 21 |  |
| PROCESS_LOAD_FAILURE_TOOL_CAPABILITY_INSUFFICIENT | 22 |  |
| PROCESS_LOAD_FAILURE_ROBOT_UNAVAILABLE | 30 | Robot related failures |
| PROCESS_LOAD_FAILURE_ROBOT_TOOLING_MISMATCH | 31 |  |
| PROCESS_LOAD_FAILURE_NO_QUALIFIED_OPERATOR | 40 | Agent/operator related failures

A human is required but no worker with valid skills exists. |
| PROCESS_LOAD_FAILURE_NO_FEASIBLE_ACTOR | 41 | No actor type can perform the task. |
| PROCESS_LOAD_FAILURE_REQUIRED_SKILL_RESTRICTED | 42 |  |
| PROCESS_LOAD_FAILURE_REQUIRED_SKILL_EXPIRED | 43 |  |
| PROCESS_LOAD_FAILURE_COLLABORATION_MODE_UNSUPPORTED | 50 | Safety / collaboration related failures |
| PROCESS_LOAD_FAILURE_SAFETY_MODE_MISMATCH | 51 |  |
| PROCESS_LOAD_FAILURE_VISION_ASSET_UNAVAILABLE | 60 | Validation related failures |
| PROCESS_LOAD_FAILURE_VALIDATION_SOURCE_MISSING | 61 |  |
| PROCESS_LOAD_FAILURE_NO_FEASIBLE_VALIDATION_METHOD | 62 |  |
| PROCESS_LOAD_FAILURE_LINE_NOT_FOUND | 70 | Line related failures |
| PROCESS_LOAD_FAILURE_LINE_CLOSED | 71 |  |
| PROCESS_LOAD_FAILURE_LINE_BUSY | 72 |  |
| PROCESS_LOAD_FAILURE_LINE_BLOCKED | 73 |  |
| PROCESS_LOAD_FAILURE_CELL_NOT_FOUND | 80 | Cell related failures |
| PROCESS_LOAD_FAILURE_CELL_CLOSED | 81 |  |
| PROCESS_LOAD_FAILURE_CELL_BUSY | 82 |  |
| PROCESS_LOAD_FAILURE_CELL_BLOCKED | 83 |  |
| PROCESS_LOAD_FAILURE_STATION_NOT_FOUND | 90 | Station related failures |
| PROCESS_LOAD_FAILURE_STATION_CLOSED | 91 |  |
| PROCESS_LOAD_FAILURE_STATION_BUSY | 92 |  |
| PROCESS_LOAD_FAILURE_STATION_BLOCKED | 93 |  |
| PROCESS_LOAD_FAILURE_REQUIRED_PART_NOT_PRESENT | 100 | Part related failures |



<a name="runtime-v1-ProcessLoadStatus"></a>

### ProcessLoadStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_LOAD_STATUS_UNSPECIFIED | 0 |  |
| PROCESS_LOAD_STATUS_PRECHECK_FAILED | 1 |  |
| PROCESS_LOAD_STATUS_READY | 2 | feasible, but not instantiated (dry run) |
| PROCESS_LOAD_STATUS_LOADED | 3 | feasible and instantiated |



<a name="runtime-v1-ProcessLoadStrategy"></a>

### ProcessLoadStrategy


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_LOAD_STRATEGY_UNSPECIFIED | 0 |  |
| PROCESS_LOAD_STRATEGY_FIRST_FEASIBLE | 1 | Prefer the first feasible candidate found. |
| PROCESS_LOAD_STRATEGY_PREFER_AVAILABLE | 2 | Prefer OPEN stations over BUSY ones, and BUSY over queued ones. |
| PROCESS_LOAD_STRATEGY_PREFER_TARGET_SCOPE | 3 | Prefer keeping work inside the explicitly selected cell if one is set. |
| PROCESS_LOAD_STRATEGY_BEST_MATCH | 4 | Prefer the candidate with the strongest resource/actor match. |



<a name="runtime-v1-ProcessRunIssueSeverity"></a>

### ProcessRunIssueSeverity


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_RUN_ISSUE_SEVERITY_UNSPECIFIED | 0 |  |
| PROCESS_RUN_ISSUE_SEVERITY_BLOCKING | 1 | Run cannot start. Some reasons: no compatible fixture, required tool missing, robot required but unavailable, safety mode incompatible, no feasible actor for only-human/only-robot task |
| PROCESS_RUN_ISSUE_SEVERITY_WARNING | 2 | Run may start, but quality/performance may suffer. Examples: preferred robot unavailable (but human can do task), calibration expires soon, only one qualified actor available, vision unavailable but manual confirmation allowed. |



<a name="runtime-v1-ProcessRunPrecheckStatus"></a>

### ProcessRunPrecheckStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_RUN_PRECHECK_STATUS_UNSPECIFIED | 0 |  |
| PROCESS_RUN_PRECHECK_STATUS_OK | 1 | Neither warning nor blocking issues |
| PROCESS_RUN_PRECHECK_STATUS_OK_WITH_WARNINGS | 2 | One or more warning issues, but no blocking |
| PROCESS_RUN_PRECHECK_STATUS_BLOCKED | 3 | One or more blocking issues |



<a name="runtime-v1-RequirementImportance"></a>

### RequirementImportance


| Name | Number | Description |
| ---- | ------ | ----------- |
| REQUIREMENT_IMPORTANCE_UNSPECIFIED | 0 |  |
| REQUIREMENT_IMPORTANCE_REQUIRED | 1 |  |
| REQUIREMENT_IMPORTANCE_PREFERRED | 2 |  |










<a name="runtime_v1_process_run_definitions-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/process_run_definitions.proto



<a name="runtime-v1-ProcessRunDefinitions"></a>

### ProcessRunDefinitions
ProcessRunDefinitions are the authoring definitions of a process run: the
recipe it was loaded from, the recipe&#39;s sequence and task definitions, and
the part definitions those tasks target (task.target.product.part_definition_id).

A run is pinned to the definitions it was loaded with, including a queued
run, which keeps the definitions its precheck checked. Editing or deleting a
definition afterwards only affects runs loaded later. Clients resolve a
run&#39;s recipe, sequence, task and part definitions through this message only;
the global definition stores hold the current versions, which can differ.

AR content (AR configs, feedback, actions and functions) isn&#39;t pinned: it
stays live, so guidance can be authored in-situ while a run is active. Live
AR content reads its process data through the run&#39;s pinned definitions.

The recipe and part definitions carry the revisions the run uses, the same
as ProcessRun.process_recipe_revision and part_definition_revisions; the
sequence and task definitions are those of the recipe revision. A client
compares them with the current revisions to tell whether a definition has
changed since the run was loaded.

The pinned definitions are kept while the run is active and for a
retention period after it is done or aborted (configured in the backend,
two weeks by default; 0 keeps them forever). After that, source is LATEST.

Published as an added event when a run is loaded, with the process run ID
as the entity ID, and fetched with ProcessRunDefinitionsRequest.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| process_run_id | [string](#string) |  |  |
| source | [ProcessRunDefinitionsSource](#runtime-v1-ProcessRunDefinitionsSource) |  |  |
| pinned_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  | When the run was loaded and its definitions pinned. Set when source is PINNED. |
| recipe | [process.v1.ProcessRecipe](#process-v1-ProcessRecipe) |  |  |
| sequence_definitions | [process.v1.SequenceDefinition](#process-v1-SequenceDefinition) | repeated |  |
| task_definitions | [process.v1.TaskDefinition](#process-v1-TaskDefinition) | repeated |  |
| part_definitions | [product.v1.PartDefinition](#product-v1-PartDefinition) | repeated |  |






<a name="runtime-v1-ProcessRunDefinitionsRequest"></a>

### ProcessRunDefinitionsRequest
ProcessRunDefinitionsRequest fetches the definitions of a process run. See
ProcessRunDefinitions for which version is returned.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| process_run_id | [string](#string) |  |  |








<a name="runtime-v1-ProcessRunDefinitionsSource"></a>

### ProcessRunDefinitionsSource
ProcessRunDefinitionsSource says which version of the definitions a
ProcessRunDefinitions holds.

| Name | Number | Description |
| ---- | ------ | ----------- |
| PROCESS_RUN_DEFINITIONS_SOURCE_UNSPECIFIED | 0 |  |
| PROCESS_RUN_DEFINITIONS_SOURCE_PINNED | 1 | The definitions the run was loaded with. The run keeps using these while it is active, whatever happens to the definitions afterwards. |
| PROCESS_RUN_DEFINITIONS_SOURCE_LATEST | 2 | The run ended longer ago than the retention period, so its pinned definitions are no longer kept and these are the current versions. Definitions deleted since the run was loaded are missing. Show the run with a note that this isn&#39;t the version it used. |










<a name="runtime_v1_runtime_requests-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/runtime_requests.proto



<a name="runtime-v1-ProcessAbortRequest"></a>

### ProcessAbortRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| process_run_id | [string](#string) |  |  |
| reason | [string](#string) |  |  |
| expected_revision | [uint64](#uint64) |  | Revision of the ProcessRun on which this request is based. |






<a name="runtime-v1-SequenceCompleteRequest"></a>

### SequenceCompleteRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| sequence_run_id | [string](#string) |  |  |
| expected_revision | [uint64](#uint64) |  | Revision of the SequenceRun on which this request is based. |






<a name="runtime-v1-SequenceReassignRequest"></a>

### SequenceReassignRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| sequence_run_id | [string](#string) |  |  |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| expected_revision | [uint64](#uint64) |  | Revision of the SequenceRun on which this request is based. |






<a name="runtime-v1-TaskProgressUpdate"></a>

### TaskProgressUpdate



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| task_run_id | [string](#string) |  |  |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| message | [string](#string) |  |  |
| elapsed_time | [int32](#int32) |  | elapsed time in seconds |
| estimated_time_left | [int32](#int32) |  | estimated time left in seconds |
| expected_revision | [uint64](#uint64) |  | Revision of the TaskRun on which this request is based. |
| phase | [TaskProgressPhase](#runtime-v1-TaskProgressPhase) |  | Optional semantic execution phase. UNSPECIFIED preserves compatibility with phase-unaware reporters. |
| phase_confidence | [float](#float) | optional | Reporter confidence in phase, from 0 (no confidence) to 1 (fully confident). |






<a name="runtime-v1-TaskReassignRequest"></a>

### TaskReassignRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| task_run_id | [string](#string) |  |  |
| actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| expected_revision | [uint64](#uint64) |  | Revision of the TaskRun on which this request is based. |






<a name="runtime-v1-TaskStateChangeRequest"></a>

### TaskStateChangeRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| task_run_id | [string](#string) |  |  |
| state | [TaskStateRequest](#runtime-v1-TaskStateRequest) |  |  |
| failure_code | [string](#string) |  | Machine-readable failure reason supplied with TASK_STATE_REQUEST_FAILED. |
| failure_message | [string](#string) |  | Human-readable failure reason supplied with TASK_STATE_REQUEST_FAILED. |
| expected_revision | [uint64](#uint64) |  | Revision of the TaskRun on which this request is based. |








<a name="runtime-v1-TaskProgressPhase"></a>

### TaskProgressPhase
Fine-grained progress within an in-progress task. This complements
TaskRunState and deliberately does not include a completed phase; completion
is represented by TASK_RUN_STATE_DONE.

| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_PROGRESS_PHASE_UNSPECIFIED | 0 |  |
| TASK_PROGRESS_PHASE_PREPARING | 1 | The actor is preparing for starting the task |
| TASK_PROGRESS_PHASE_ACQUIRING_RESOURCES | 2 | The actor is acquiring resources for the task |
| TASK_PROGRESS_PHASE_LOCATING | 3 | The actor is finding the target, part, tool, or work area. |
| TASK_PROGRESS_PHASE_APPROACHING | 4 | The actor is moving toward the target or preferred pre-target pose. |
| TASK_PROGRESS_PHASE_EXECUTING | 5 | The actor is executing the task |
| TASK_PROGRESS_PHASE_POSITIONING | 6 | The actor is aligning, inserting, or otherwise establishing the target pose. |
| TASK_PROGRESS_PHASE_VERIFYING | 7 | The task result is being checked against its validation requirements. |
| TASK_PROGRESS_PHASE_READY_TO_COMPLETE | 8 | All known requirements are satisfied and the task may be completed. |



<a name="runtime-v1-TaskStateRequest"></a>

### TaskStateRequest


| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_STATE_REQUEST_UNSPECIFIED | 0 | Invalid sentinel; callers must request an explicit state transition. |
| TASK_STATE_REQUEST_IN_PROGRESS | 1 | Start a ready task, resume a suspended task, or retry a failed task. |
| TASK_STATE_REQUEST_DONE | 2 | Report that the task successfully achieved its intended outcome. |
| TASK_STATE_REQUEST_UNDO | 3 | Report that an undoable completed task has been reversed and return it to ready. |
| TASK_STATE_REQUEST_FAILED | 4 | Report that an attempted task did not achieve its intended outcome. A failed task remains recoverable through IN_PROGRESS or RESET. |
| TASK_STATE_REQUEST_SUSPENDED | 5 | Pause an in-progress task without completing or failing it so it can be resumed later. |
| TASK_STATE_REQUEST_RESET | 6 | Reset a failed task to ready so that it can be replanned, reassigned, or restarted. |










<a name="runtime_v1_sequence_run-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/sequence_run.proto



<a name="runtime-v1-SequenceRun"></a>

### SequenceRun



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| sequence_definition_id | [string](#string) |  |  |
| parent_sequence_run_id | [string](#string) |  |  |
| child_sequence_run_ids | [string](#string) | repeated |  |
| child_task_run_ids | [string](#string) | repeated |  |
| state | [SequenceRunState](#runtime-v1-SequenceRunState) |  |  |
| completed_tasks | [int32](#int32) |  |  |
| can_bulk_complete | [bool](#bool) |  |  |
| assigned_actors | [common.v1.ActorRef](#common-v1-ActorRef) | repeated | a derived set calculated from descendant TaskRuns. |
| revision | [uint64](#uint64) |  | Revision used to prevent concurrent state changes and reassignments from overwriting one another. Starts at 1. |






<a name="runtime-v1-SequenceRuns"></a>

### SequenceRuns



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [SequenceRun](#runtime-v1-SequenceRun) | repeated |  |








<a name="runtime-v1-SequenceRunState"></a>

### SequenceRunState


| Name | Number | Description |
| ---- | ------ | ----------- |
| SEQUENCE_RUN_STATE_UNSPECIFIED | 0 |  |
| SEQUENCE_RUN_STATE_NOT_READY | 1 |  |
| SEQUENCE_RUN_STATE_READY | 2 |  |
| SEQUENCE_RUN_STATE_IN_PROGRESS | 3 |  |
| SEQUENCE_RUN_STATE_DONE | 4 |  |
| SEQUENCE_RUN_STATE_ABORTED | 5 |  |










<a name="runtime_v1_task_run-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/task_run.proto



<a name="runtime-v1-TaskRun"></a>

### TaskRun



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| task_definition_id | [string](#string) |  |  |
| parent_sequence_run_id | [string](#string) |  |  |
| state | [TaskRunState](#runtime-v1-TaskRunState) |  |  |
| candidate_actors | [common.v1.ActorRef](#common-v1-ActorRef) | repeated |  |
| assigned_actor | [common.v1.ActorRef](#common-v1-ActorRef) |  | is the authoritative current task assignment. |
| can_do | [bool](#bool) |  |  |
| can_undo | [bool](#bool) |  |  |
| workable_horizon | [int32](#int32) |  | steps needed to complete before this step is workable. |
| estimated_duration | [common.v1.EstimatedDuration](#common-v1-EstimatedDuration) |  |  |
| started_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| completed_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| failure_code | [string](#string) |  | Machine-readable reason for the current FAILED state. |
| failure_message | [string](#string) |  | Human-readable reason for the current FAILED state. |
| binding | [TaskRuntimeBinding](#runtime-v1-TaskRuntimeBinding) |  |  |
| restrictions | [RuntimeRestriction](#runtime-v1-RuntimeRestriction) | repeated | Effective runtime restrictions that currently apply to this task.

These restrictions are the effective restrictions for the currently assigned actor and execution context. They may be copied from candidate-level evaluation results during assignment or reassignment.

Examples: - AR guidance required because the assigned actor&#39;s skill is restricted - supervisor approval required before completion - tool feedback required due to safety/quality constraints |
| candidate_actor_evaluations | [CandidateActorEvaluation](#runtime-v1-CandidateActorEvaluation) | repeated |  |
| actor_assignment_status | [TaskActorAssignmentStatus](#runtime-v1-TaskActorAssignmentStatus) |  | Current actor-assignment resolution for this task. |
| revision | [uint64](#uint64) |  | Revision used to prevent concurrent state changes and reassignments from overwriting one another. Starts at 1. |
| done_before_load | [bool](#bool) |  | The task was done before the run was loaded (ProcessLoadRequest.done_task_definition_ids, cobotar/protocol#28): it started DONE, so it has no actor, start time or execution evidence from this run. Undoing it clears the flag. |






<a name="runtime-v1-TaskRuns"></a>

### TaskRuns



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [TaskRun](#runtime-v1-TaskRun) | repeated |  |






<a name="runtime-v1-TaskRuntimeBinding"></a>

### TaskRuntimeBinding
Concrete runtime/deployment bindings resolved for this task run.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| asset_instance_id | [string](#string) |  | Concrete asset selected for this task run. |
| station_id | [string](#string) |  | Concrete station in which the task runs. |
| cell_id | [string](#string) |  | Concrete cell in which the task runs. |
| container_slot | [resources.v1.ContainerSlotRef](#resources-v1-ContainerSlotRef) |  | Concrete container slot selected for source or destination work. |
| candidate_part_instance_ids | [string](#string) | repeated | Candidate parts. Notice that their availability must be checked during runtime. Also, new candidates might be available. |
| tool | [TaskToolProvision](#runtime-v1-TaskToolProvision) |  | How the assigned actor meets the task&#39;s tool requirement, e.g. by hand or with a tool to pick up. Unset when the task has no tool requirement or no actor is assigned; it changes with the assignment. |








<a name="runtime-v1-TaskRunState"></a>

### TaskRunState


| Name | Number | Description |
| ---- | ------ | ----------- |
| TASK_RUN_STATE_UNSPECIFIED | 0 | Invalid sentinel; persisted task runs must have a concrete runtime state. |
| TASK_RUN_STATE_NOT_READY | 1 | The task is blocked by sequence ordering, prerequisites, or runtime conditions. |
| TASK_RUN_STATE_READY | 2 | The task is eligible to start when its actor and runtime requirements are satisfied. |
| TASK_RUN_STATE_IN_PROGRESS | 3 | The task has started, resumed, or is being retried. |
| TASK_RUN_STATE_DONE | 4 | The task successfully achieved its intended outcome. |
| TASK_RUN_STATE_FAILED | 5 | The task was attempted but did not achieve its intended outcome. It may be retried or reset; aborting the owning process remains a separate action. |
| TASK_RUN_STATE_ABORTED | 6 | The task was stopped because its owning process was aborted and cannot resume. |
| TASK_RUN_STATE_SUSPENDED | 7 | The task is paused after starting and may later resume in progress. |










<a name="runtime_v1_validation_result-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## runtime/v1/validation_result.proto



<a name="runtime-v1-ValidationResult"></a>

### ValidationResult



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| task_run_id | [string](#string) |  |  |
| status | [ValidationStatus](#runtime-v1-ValidationStatus) |  |  |
| method | [string](#string) |  | tool_feedback / vision / manual / external_qc |
| validated_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| measurements | [common.v1.KeyValueConstraint](#common-v1-KeyValueConstraint) | repeated |  |
| validated_by_actor | [common.v1.ActorRef](#common-v1-ActorRef) |  |  |
| comment | [string](#string) |  |  |








<a name="runtime-v1-ValidationStatus"></a>

### ValidationStatus


| Name | Number | Description |
| ---- | ------ | ----------- |
| VALIDATION_STATUS_UNSPECIFIED | 0 |  |
| VALIDATION_STATUS_PENDING | 1 |  |
| VALIDATION_STATUS_PASSED | 2 |  |
| VALIDATION_STATUS_FAILED | 3 |  |
| VALIDATION_STATUS_BYPASSED | 4 |  |










<a name="seed_v1_seed-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## seed/v1/seed.proto



<a name="seed-v1-Seed"></a>

### Seed



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| lines | [resources.v1.LineDefinition](#resources-v1-LineDefinition) | repeated |  |
| cells | [resources.v1.CellDefinition](#resources-v1-CellDefinition) | repeated |  |
| stations | [resources.v1.StationDefinition](#resources-v1-StationDefinition) | repeated |  |
| workers | [resources.v1.WorkerDefinition](#resources-v1-WorkerDefinition) | repeated |  |
| robot_definitions | [resources.v1.RobotDefinition](#resources-v1-RobotDefinition) | repeated |  |
| robot_instances | [resources.v1.RobotInstance](#resources-v1-RobotInstance) | repeated |  |
| skills | [capability.v1.SkillDefinition](#capability-v1-SkillDefinition) | repeated |  |
| actor_skills | [capability.v1.ActorSkill](#capability-v1-ActorSkill) | repeated |  |
| devices | [resources.v1.DeviceMessage](#resources-v1-DeviceMessage) | repeated |  |
| models | [resources.v1.ModelArtifact](#resources-v1-ModelArtifact) | repeated |  |
| asset_definitions | [resources.v1.AssetDefinition](#resources-v1-AssetDefinition) | repeated |  |
| asset_instances | [resources.v1.AssetInstance](#resources-v1-AssetInstance) | repeated |  |
| container_definitions | [resources.v1.ContainerDefinition](#resources-v1-ContainerDefinition) | repeated |  |
| container_instances | [resources.v1.ContainerInstance](#resources-v1-ContainerInstance) | repeated |  |
| tool_definitions | [resources.v1.ToolDefinition](#resources-v1-ToolDefinition) | repeated |  |
| tool_instances | [resources.v1.ToolInstance](#resources-v1-ToolInstance) | repeated |  |
| markers | [resources.v1.MarkerInstance](#resources-v1-MarkerInstance) | repeated |  |
| part_families | [product.v1.PartFamily](#product-v1-PartFamily) | repeated |  |
| part_definitions | [product.v1.PartDefinition](#product-v1-PartDefinition) | repeated |  |
| part_instances | [product.v1.PartInstance](#product-v1-PartInstance) | repeated |  |
| products | [product.v1.ProductDefinition](#product-v1-ProductDefinition) | repeated |  |
| recipes | [process.v1.ProcessRecipe](#process-v1-ProcessRecipe) | repeated |  |
| sequences | [process.v1.SequenceDefinition](#process-v1-SequenceDefinition) | repeated |  |
| tasks | [process.v1.TaskDefinition](#process-v1-TaskDefinition) | repeated |  |
| processes | [runtime.v1.ProcessRun](#runtime-v1-ProcessRun) | repeated |  |
| sequence_runs | [runtime.v1.SequenceRun](#runtime-v1-SequenceRun) | repeated |  |
| task_runs | [runtime.v1.TaskRun](#runtime-v1-TaskRun) | repeated |  |
| feedback | [ar.v1.FeedbackMessage](#ar-v1-FeedbackMessage) | repeated |  |
| actions | [ar.v1.ActionMessage](#ar-v1-ActionMessage) | repeated |  |















<a name="seed_v1_seed_file-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## seed/v1/seed_file.proto



<a name="seed-v1-SeedFile"></a>

### SeedFile



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| file | [string](#string) |  |  |






<a name="seed-v1-SeedFiles"></a>

### SeedFiles



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| items | [SeedFile](#seed-v1-SeedFile) | repeated |  |















<a name="seed_v1_seed_request-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## seed/v1/seed_request.proto



<a name="seed-v1-LoadSeedRequest"></a>

### LoadSeedRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |






<a name="seed-v1-SaveSeedRequest"></a>

### SaveSeedRequest



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| name | [string](#string) |  |  |
| icon | [string](#string) |  |  |
| description | [string](#string) |  |  |
| include | [SaveSeedEntity](#seed-v1-SaveSeedEntity) | repeated |  |
| exclude | [SaveSeedEntity](#seed-v1-SaveSeedEntity) | repeated |  |








<a name="seed-v1-SaveSeedEntity"></a>

### SaveSeedEntity


| Name | Number | Description |
| ---- | ------ | ----------- |
| SAVE_SEED_ENTITY_UNSPECIFIED | 0 |  |
| SAVE_SEED_ENTITY_LINES | 1 |  |
| SAVE_SEED_ENTITY_CELLS | 2 |  |
| SAVE_SEED_ENTITY_STATIONS | 3 |  |
| SAVE_SEED_ENTITY_WORKERS | 10 |  |
| SAVE_SEED_ENTITY_ROBOT_DEFINITIONS | 11 |  |
| SAVE_SEED_ENTITY_ROBOT_INSTANCES | 12 |  |
| SAVE_SEED_ENTITY_SKILLS | 13 |  |
| SAVE_SEED_ENTITY_ACTOR_SKILLS | 14 |  |
| SAVE_SEED_ENTITY_DEVICES | 15 |  |
| SAVE_SEED_ENTITY_MODELS | 20 |  |
| SAVE_SEED_ENTITY_ASSET_DEFINITIONS | 30 |  |
| SAVE_SEED_ENTITY_ASSET_INSTANCES | 31 |  |
| SAVE_SEED_ENTITY_CONTAINER_DEFINITIONS | 32 |  |
| SAVE_SEED_ENTITY_CONTAINER_INSTANCES | 33 |  |
| SAVE_SEED_ENTITY_TOOL_DEFINITIONS | 34 |  |
| SAVE_SEED_ENTITY_TOOL_INSTANCES | 35 |  |
| SAVE_SEED_ENTITY_MARKERS | 36 |  |
| SAVE_SEED_ENTITY_PART_FAMILIES | 39 |  |
| SAVE_SEED_ENTITY_PART_DEFINITIONS | 40 |  |
| SAVE_SEED_ENTITY_PART_INSTANCES | 41 |  |
| SAVE_SEED_ENTITY_PRODUCTS | 42 |  |
| SAVE_SEED_ENTITY_RECIPES | 43 |  |
| SAVE_SEED_ENTITY_SEQUENCES | 44 |  |
| SAVE_SEED_ENTITY_TASKS | 45 |  |
| SAVE_SEED_ENTITY_PROCESSES | 50 |  |
| SAVE_SEED_ENTITY_SEQUENCE_RUNS | 51 |  |
| SAVE_SEED_ENTITY_TASK_RUNS | 52 |  |
| SAVE_SEED_ENTITY_FEEDBACK | 60 |  |
| SAVE_SEED_ENTITY_ACTIONS | 61 |  |










<a name="service_v1_ar_client-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## service/v1/ar_client.proto



<a name="service-v1-ARClientMessage"></a>

### ARClientMessage



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| role | [ARClientRole](#service-v1-ARClientRole) |  |  |
| operator_id | [string](#string) |  |  |








<a name="service-v1-ARClientRole"></a>

### ARClientRole


| Name | Number | Description |
| ---- | ------ | ----------- |
| AR_CLIENT_ROLE_UNSPECIFIED | 0 |  |
| AR_CLIENT_ROLE_MAIN | 1 |  |
| AR_CLIENT_ROLE_SPECTATOR | 2 |  |










<a name="service_v1_server-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## service/v1/server.proto



<a name="service-v1-ServerHeartbeat"></a>

### ServerHeartbeat



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| service | [string](#string) |  | e.g. &#34;backend&#34; |
| server_id | [string](#string) |  | stable id (hostname/uuid) |
| epoch | [uint64](#uint64) |  | increments on restart (same concept as your restart storm protection) |
| unix_ms | [int64](#int64) |  | server time |
| ip | [string](#string) |  | ip of server |






<a name="service-v1-ServerInfo"></a>

### ServerInfo



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| service | [string](#string) |  | E.g. &#34;backend&#34; |
| instance_id | [string](#string) |  | random UUID per process start |
| epoch | [uint64](#uint64) |  | Increments each restart (or derived) |
| started_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |
| reset_reason | [string](#string) |  | &#34;process_restart&#34;, &#34;storage_loaded&#34; or &#34;storage_cleared&#34; in event.server.restarted; &#34;info_request&#34; in replies to get.backend.info |
| data_wiped | [bool](#bool) |  | If true clients should strongly consider refetching data |















<a name="service_v1_status-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## service/v1/status.proto



<a name="service-v1-ServiceStatus"></a>

### ServiceStatus



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| id | [string](#string) |  |  |
| name | [string](#string) |  |  |
| description | [string](#string) |  |  |
| type | [string](#string) |  |  |
| ip | [string](#string) |  |  |
| status | [Status](#service-v1-Status) |  |  |








<a name="service-v1-Status"></a>

### Status


| Name | Number | Description |
| ---- | ------ | ----------- |
| STATUS_UNSPECIFIED | 0 |  |
| STATUS_OFFLINE | 1 |  |
| STATUS_ONLINE | 2 |  |










<a name="service_v1_storage-proto"></a>
<p align="right"><a href="#top">Top</a></p>

## service/v1/storage.proto



<a name="service-v1-StorageClearRequest"></a>

### StorageClearRequest
StorageClearRequest asks Authoring to remove all stored data. The caller
must copy the current ServerInfo.instance_id into confirmation_instance_id;
this prevents a stale confirmation from clearing a restarted backend. After
a clear, Authoring restarts in place and publishes `event.server.restarted`
with `data_wiped: true` and `reset_reason: &#34;storage_cleared&#34;`.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| apply_configured_seeds | [bool](#bool) | optional |  |
| confirmation_instance_id | [string](#string) |  |  |






<a name="service-v1-StorageCollectGarbageRequest"></a>

### StorageCollectGarbageRequest
StorageCollectGarbageRequest asks Authoring to remove the uploaded model
files that nothing refers to (cobotar/Authoring#17). Model files are
uploaded under content-addressed keys, `&lt;kind&gt;/&lt;sha256&gt;/&lt;filename&gt;`
(resources.v1.UploadedObject), and several models can share one, so
deleting a model leaves its files; this command removes them later.

A file is removed when it is in a bucket that models&#39; files are in, has a
content-addressed key, is older than min_age, no model refers to it, and no
dump in the `dumps` bucket lists it in its manifest (so a dump can still be
loaded with its files). Files under other keys, such as seeded ones, are
never removed.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| dry_run | [bool](#bool) |  | List the files that would be removed, without removing them. |
| min_age | [google.protobuf.Duration](#google-protobuf-Duration) |  | Keep files younger than this, e.g. ones uploaded for a model that is being created. One hour when unset. |






<a name="service-v1-StorageCollectGarbageResult"></a>

### StorageCollectGarbageResult
StorageCollectGarbageResult lists the files a StorageCollectGarbageRequest
removed, or would remove when it was a dry run. A failed collection
returns Response instead.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| dry_run | [bool](#bool) |  |  |
| removed | [StorageObject](#service-v1-StorageObject) | repeated |  |
| removed_bytes | [uint64](#uint64) |  |  |
| kept | [uint64](#uint64) |  | How many content-addressed files were kept because something refers to them or they are younger than min_age. |






<a name="service-v1-StorageDumpRequest"></a>

### StorageDumpRequest
StorageDumpRequest asks Authoring to write a logical dump to the `dumps`
object-store bucket. object_name is the name within that bucket, not a path
on the Authoring host.

A dump is a ZIP file with:
  - `manifest.json`: `format_version` (1), `data_version` (the stored data&#39;s
    version, see cobotar/Authoring#72), `protocol_version`,
    `authoring_version`, `created_at` (RFC 3339), `seed_record` (the
    fingerprint, mode, files and time of the seeds the data was seeded from,
    if any), `entity_counts` (per kind) and `files` (the object-store files
    that entities refer to, by bucket, key and SHA-256; the files themselves
    aren&#39;t in the dump);
  - one `&lt;kind&gt;.jsonl` file per entity kind, e.g. `station.jsonl`, with one
    JSON object per line: `id`, `revision` and `entity`, the entity as
    protojson with proto field names.

A dump loads only into an Authoring that reads the same data version.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| object_name | [string](#string) |  |  |






<a name="service-v1-StorageDumpResult"></a>

### StorageDumpResult
StorageDumpResult describes a dump successfully stored in the `dumps`
object-store bucket. A failed dump returns Response instead.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| object_name | [string](#string) |  |  |
| size_bytes | [uint64](#uint64) |  |  |
| entity_counts | [StorageDumpResult.EntityCountsEntry](#service-v1-StorageDumpResult-EntityCountsEntry) | repeated |  |
| created_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |






<a name="service-v1-StorageDumpResult-EntityCountsEntry"></a>

### StorageDumpResult.EntityCountsEntry



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [uint64](#uint64) |  |  |






<a name="service-v1-StorageInfo"></a>

### StorageInfo
StorageInfo describes the current Authoring store. backend identifies the
storage implementation, for example &#34;sqlite&#34; or &#34;postgresql&#34;. instance_id
is the value a caller must repeat when sending StorageClearRequest.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| backend | [string](#string) |  |  |
| instance_id | [string](#string) |  |  |
| size_bytes | [uint64](#uint64) |  |  |
| entity_counts | [StorageInfo.EntityCountsEntry](#service-v1-StorageInfo-EntityCountsEntry) | repeated |  |
| seed_record | [StorageSeedRecord](#service-v1-StorageSeedRecord) |  |  |
| experimenter_mode | [bool](#bool) |  |  |
| last_dump_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |






<a name="service-v1-StorageInfo-EntityCountsEntry"></a>

### StorageInfo.EntityCountsEntry



| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| key | [string](#string) |  |  |
| value | [uint64](#uint64) |  |  |






<a name="service-v1-StorageLoadRequest"></a>

### StorageLoadRequest
StorageLoadRequest asks Authoring to replace its stored data with the dump
identified by object_name in the `dumps` object-store bucket. Authoring
checks the whole dump first; a dump that fails a check changes nothing.
After a load, Authoring restarts in place: it publishes
`event.server.restarted` with `data_wiped: true` and `reset_reason:
&#34;storage_loaded&#34;`, so clients refetch, and aborts the process runs that were
active in the dump.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| object_name | [string](#string) |  |  |






<a name="service-v1-StorageObject"></a>

### StorageObject
StorageObject is a file in an object-store bucket.


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| bucket | [string](#string) |  |  |
| key | [string](#string) |  |  |
| size_bytes | [uint64](#uint64) |  |  |






<a name="service-v1-StorageSeedRecord"></a>

### StorageSeedRecord
StorageSeedRecord identifies the configured seed composition most recently
applied to the stored data. It is absent when no seed composition has been
applied or when its provenance is unknown (for example after loading an old
dump that did not record it).


| Field | Type | Label | Description |
| ----- | ---- | ----- | ----------- |
| fingerprint | [string](#string) |  |  |
| applied_at | [google.protobuf.Timestamp](#google-protobuf-Timestamp) |  |  |















## Scalar Value Types

| .proto Type | Notes | C++ | Java | Python | Go | C# | PHP | Ruby |
| ----------- | ----- | --- | ---- | ------ | -- | -- | --- | ---- |
| <a name="double" /> double |  | double | double | float | float64 | double | float | Float |
| <a name="float" /> float |  | float | float | float | float32 | float | float | Float |
| <a name="int32" /> int32 | Uses variable-length encoding. Inefficient for encoding negative numbers – if your field is likely to have negative values, use sint32 instead. | int32 | int | int | int32 | int | integer | Bignum or Fixnum (as required) |
| <a name="int64" /> int64 | Uses variable-length encoding. Inefficient for encoding negative numbers – if your field is likely to have negative values, use sint64 instead. | int64 | long | int/long | int64 | long | integer/string | Bignum |
| <a name="uint32" /> uint32 | Uses variable-length encoding. | uint32 | int | int/long | uint32 | uint | integer | Bignum or Fixnum (as required) |
| <a name="uint64" /> uint64 | Uses variable-length encoding. | uint64 | long | int/long | uint64 | ulong | integer/string | Bignum or Fixnum (as required) |
| <a name="sint32" /> sint32 | Uses variable-length encoding. Signed int value. These more efficiently encode negative numbers than regular int32s. | int32 | int | int | int32 | int | integer | Bignum or Fixnum (as required) |
| <a name="sint64" /> sint64 | Uses variable-length encoding. Signed int value. These more efficiently encode negative numbers than regular int64s. | int64 | long | int/long | int64 | long | integer/string | Bignum |
| <a name="fixed32" /> fixed32 | Always four bytes. More efficient than uint32 if values are often greater than 2^28. | uint32 | int | int | uint32 | uint | integer | Bignum or Fixnum (as required) |
| <a name="fixed64" /> fixed64 | Always eight bytes. More efficient than uint64 if values are often greater than 2^56. | uint64 | long | int/long | uint64 | ulong | integer/string | Bignum |
| <a name="sfixed32" /> sfixed32 | Always four bytes. | int32 | int | int | int32 | int | integer | Bignum or Fixnum (as required) |
| <a name="sfixed64" /> sfixed64 | Always eight bytes. | int64 | long | int/long | int64 | long | integer/string | Bignum |
| <a name="bool" /> bool |  | bool | boolean | boolean | bool | bool | boolean | TrueClass/FalseClass |
| <a name="string" /> string | A string must always contain UTF-8 encoded or 7-bit ASCII text. | string | String | str/unicode | string | string | string | String (UTF-8) |
| <a name="bytes" /> bytes | May contain any arbitrary sequence of bytes. | string | ByteString | str | []byte | ByteString | string | String (ASCII-8BIT) |

