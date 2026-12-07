#
# Copyright (c) 2023, RTE (http://www.rte-france.com)
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#

#
# @author Kevin Le Saulnier <kevin.lesaulnier at rte-france.com>
# @author Sylvain Bouzols <sylvain.bouzols at rte-france.com>
#

# ENV FOLDERS
DEV_FOLDER = "sql/dev/"
PROD_FOLDER = "sql/prod/"

# SQL FILES
GET_EXISTING_NETWORKS_SQL = "get_existing_networks.sql"
GET_ORPHAN_NETWORKS_SQL = "get_orphan_networks.sql"
DELETE_ORPHAN_NETWORKS_SQL = "delete_orphan_networks.sql"

# SERVICES URL
HTTP_PROTOCOL = "http://"
API_VERSION = "/v1"

GRAFANA_API = "/api"

# TODO add command parameter to set this DEV
DEV = False

DEV_HOSTNAME = "172.17.0.1" # NOSONAR S1313 : this local IP is not excluded from this sonar issue

# hostnames
GRIDEXPLORE_HOSTNAME = DEV_HOSTNAME + ":80" if DEV else "gridexplore-app" # NOSONAR : DEV is manually toggled for local development
STUDY_SERVER_HOSTNAME = DEV_HOSTNAME + ":5001" if DEV else "study-server" # NOSONAR : DEV is manually toggled for local development

NETWORK_STORE_SERVER_HOSTNAME = DEV_HOSTNAME + ":8080" if DEV else "network-store-server" # NOSONAR : DEV is manually toggled for local development
DIRECTORY_SERVER_HOSTNAME = DEV_HOSTNAME + ":5026" if DEV else "directory-server" # NOSONAR : DEV is manually toggled for local development
DYNAMIC_MAPPING_SERVER_HOSTNAME = DEV_HOSTNAME + ":5036" if DEV else "dynamic-mapping-server" # NOSONAR : DEV is manually toggled for local development
ACTIONS_SERVER_HOSTNAME = DEV_HOSTNAME + ":5022" if DEV else "actions-server" # NOSONAR : DEV is manually toggled for local development
FILTER_SERVER_HOSTNAME = DEV_HOSTNAME + ":5027" if DEV else "filter-server" # NOSONAR : DEV is manually toggled for local development
EXPLORE_SERVER_HOSTNAME = DEV_HOSTNAME + ":5029" if DEV else "explore-server" # NOSONAR : DEV is manually toggled for local development
CASE_SERVER_HOSTNAME = DEV_HOSTNAME + ":5000" if DEV else "case-server" # NOSONAR : DEV is manually toggled for local development
MODIFICATION_SERVER_HOSTNAME = DEV_HOSTNAME + ":5007" if DEV else "network-modification-server" # NOSONAR : DEV is manually toggled for local development
S3_MIGRATION_CASE_SERVER_HOSTNAME = DEV_HOSTNAME + ":5500" if DEV else "s3-case-server" # NOSONAR : DEV is manually toggled for local development

LOADFLOW_SERVER_HOSTNAME = DEV_HOSTNAME + ":5008" if DEV else "loadflow-server" # NOSONAR : DEV is manually toggled for local development
DYNAMIC_SIMULATION_SERVER_HOSTNAME = DEV_HOSTNAME + ":5032" if DEV else "dynamic-simulation-server" # NOSONAR : DEV is manually toggled for local development
SECURITY_ANALYSIS_SERVER_HOSTNAME = DEV_HOSTNAME + ":5023" if DEV else "security-analysis-server" # NOSONAR : DEV is manually toggled for local development
SENSITIVITY_ANALYSIS_SERVER_HOSTNAME = DEV_HOSTNAME + ":5030" if DEV else "sensitivity-analysis-server" # NOSONAR : DEV is manually toggled for local development
SHORTCIRCUIT_SERVER_HOSTNAME = DEV_HOSTNAME + ":5031" if DEV else "shortcircuit-server" # NOSONAR : DEV is manually toggled for local development
VOLTAGE_INIT_SERVER_HOSTNAME = DEV_HOSTNAME + ":5038" if DEV else "voltage-init-server" # NOSONAR : DEV is manually toggled for local development

GRAFANA_HOSTNAME = DEV_HOSTNAME + ":7000" if DEV else "grafana" # NOSONAR : DEV is manually toggled for local development
DEV_ELASTICSEARCH_IP = DEV_HOSTNAME
DEV_ELASTICSEARCH_URL = HTTP_PROTOCOL + DEV_HOSTNAME + ":9200"


# URLs
GRIDEXPLORE_URL = HTTP_PROTOCOL + GRIDEXPLORE_HOSTNAME

SERVER_URL = HTTP_PROTOCOL + "{serverHostName}" + API_VERSION
STUDY_SERVER_URL = HTTP_PROTOCOL + STUDY_SERVER_HOSTNAME + API_VERSION
NETWORK_STORE_SERVER_URL = HTTP_PROTOCOL + NETWORK_STORE_SERVER_HOSTNAME + API_VERSION
DIRECTORY_SERVER_URL = HTTP_PROTOCOL + DIRECTORY_SERVER_HOSTNAME + API_VERSION
DYNAMIC_MAPPING_SERVER_URL = HTTP_PROTOCOL + DYNAMIC_MAPPING_SERVER_HOSTNAME
ACTIONS_SERVER_URL = HTTP_PROTOCOL + ACTIONS_SERVER_HOSTNAME + API_VERSION
FILTER_SERVER_URL = HTTP_PROTOCOL + FILTER_SERVER_HOSTNAME + API_VERSION
EXPLORE_SERVER_URL = HTTP_PROTOCOL + EXPLORE_SERVER_HOSTNAME + API_VERSION
CASE_SERVER_URL = HTTP_PROTOCOL + CASE_SERVER_HOSTNAME + API_VERSION
MODIFICATION_SERVER_URL = HTTP_PROTOCOL + MODIFICATION_SERVER_HOSTNAME + API_VERSION
S3_MIGRATION_CASE_SERVER_URL = HTTP_PROTOCOL + S3_MIGRATION_CASE_SERVER_HOSTNAME + API_VERSION

LOADFLOW_SERVER_URL = HTTP_PROTOCOL + LOADFLOW_SERVER_HOSTNAME + API_VERSION
DYNAMIC_SIMULATION_SERVER_URL = HTTP_PROTOCOL + DYNAMIC_SIMULATION_SERVER_HOSTNAME + API_VERSION
SECURITY_ANALYSIS_SERVER_URL = HTTP_PROTOCOL + SECURITY_ANALYSIS_SERVER_HOSTNAME + API_VERSION
SENSITIVITY_ANALYSIS_SERVER_URL = HTTP_PROTOCOL + SENSITIVITY_ANALYSIS_SERVER_HOSTNAME + API_VERSION
SHORTCIRCUIT_SERVER_URL = HTTP_PROTOCOL + SHORTCIRCUIT_SERVER_HOSTNAME + API_VERSION
VOLTAGE_INIT_SERVER_URL = HTTP_PROTOCOL + VOLTAGE_INIT_SERVER_HOSTNAME + API_VERSION

SUPERVISION_USER_ID = "supervision"
SUPERVISION_USER_ID_HEADERS = {"userId": SUPERVISION_USER_ID}
ADMIN_EXPLORE_HEADERS = {"userId": SUPERVISION_USER_ID, "roles": "ADMIN_EXPLORE"}

# PATHS
GET_ACTUATOR_INFO = HTTP_PROTOCOL + "{serverHostName}/actuator/info"
GET_ELASTICSEARCH_HOST = SERVER_URL + "/supervision/elasticsearch-host"

DELETE_STUDY = STUDY_SERVER_URL + "/studies"

GET_NETWORKS = NETWORK_STORE_SERVER_URL + "/networks"
GET_NETWORK = NETWORK_STORE_SERVER_URL + "/networks/{networkId}"
MIGRATE_V211_LIMITS = NETWORK_STORE_SERVER_URL + "/migration/v211limits/{networkId}/{variantNum}"
MIGRATE_V214_TAP_CHANGER_STEPS = NETWORK_STORE_SERVER_URL + "/migration/v214tapChangeSteps/{networkId}/{variantNum}"
MIGRATE_V221_LIMITS = NETWORK_STORE_SERVER_URL + "/migration/v221limits/{networkId}/{variantNum}"

DELETE_NETWORKS = NETWORK_STORE_SERVER_URL + "/networks"

GET_ROOT_NETWORKS = STUDY_SERVER_URL + "/supervision/root-networks"
DELETE_ROOT_NETWORKS = STUDY_SERVER_URL + "/supervision/root-networks"

GET_DIRECTORY_ELEMENTS = DIRECTORY_SERVER_URL + "/supervision/elements"
GET_UNMODIFIED_DIRECTORY_ELEMENTS = DIRECTORY_SERVER_URL + "/supervision/elements/unmodified"
GET_SUPERVISION_STUDIES = STUDY_SERVER_URL + "/supervision/studies"
GET_SUPERVISION_LOADED_STUDIES = STUDY_SERVER_URL + "/supervision/studies/loaded"
GET_DYNAMIC_MAPPING_FILTERS = DYNAMIC_MAPPING_SERVER_URL + "/supervision/filters"

GET_EXPLORE_DIRECTORY_ELEMENTS = EXPLORE_SERVER_URL + "/explore/directories/{directoryUuid}/elements"
DELETE_EXPLORE_ELEMENTS = EXPLORE_SERVER_URL + "/explore/elements/{directoryUuid}"

GET_CONTINGENCY_LISTS = ACTIONS_SERVER_URL + "/supervision/contingency-lists"
GET_CONTINGENCY_LISTS_METADATA = ACTIONS_SERVER_URL + "/contingency-lists/metadata"
DELETE_CONTINGENCY_LISTS = ACTIONS_SERVER_URL + "/contingency-lists"

GET_FILTERS = FILTER_SERVER_URL + "/supervision/filters"
DELETE_FILTERS = FILTER_SERVER_URL + "/filters"

DELETE_COMPUTATION_RESULTS = STUDY_SERVER_URL + "/supervision/computation/results"

# DIRECTORY ELEMENT SHARING LINKS
RECREATE_NETWORK_MODIFICATIONS_SHARING_LINKS = STUDY_SERVER_URL + "/supervision/studies/{studyUuid}/network-modifications/sharing-links/recreate"

# DIRECTORY ELEMENT TYPES
STUDY_ELEMENT_TYPE = "STUDY"

# COMPUTATION TYPES FOR RESULTS DELETION
LOADFLOW = "LOAD_FLOW"
DYNAMIC_SIMULATION = "DYNAMIC_SIMULATION"
SECURITY_ANALYSIS = "SECURITY_ANALYSIS"
SENSITIVITY_ANALYSIS = "SENSITIVITY_ANALYSIS"
NON_EVACUATED_ENERGY_ANALYSIS = "NON_EVACUATED_ENERGY_ANALYSIS"
SHORTCIRCUIT = "SHORT_CIRCUIT"
VOLTAGE_INIT = "VOLTAGE_INITIALIZATION"

# INDEXED EQUIPMENTS
GET_PLATEFORM_INFO = GRIDEXPLORE_URL + "/idpSettings.json"
RECREATE_STUDY_INDICES = STUDY_SERVER_URL + "/supervision/studies/indices"
DELETE_STUDY_INDEXED_EQUIPMENTS_BY_NETWORK_UUID = STUDY_SERVER_URL + "/supervision/studies/{networkUuid}/indexed-equipments-by-network-uuid"
DELETE_STUDY_NODES_BUILDS = STUDY_SERVER_URL + "/supervision/studies/{studyUuid}/nodes/builds"
UNLOAD_STUDY = STUDY_SERVER_URL + "/studies/{studyUuid}/unload"
GET_STUDIES_INDEXED_STUDIES_COUNT = STUDY_SERVER_URL + "/supervision/studies/indexation-count"
GET_STUDIES_INDEXED_EQUIPMENTS_COUNT = STUDY_SERVER_URL + "/supervision/equipments/indexation-count"
GET_STUDIES_INDEXED_TOMBSTONED_EQUIPMENTS_COUNT = STUDY_SERVER_URL + "/supervision/tombstoned-equipments/indexation-count"
GET_STUDIES_INDEXED_STUDIES_INDEX_NAME = STUDY_SERVER_URL + "/supervision/studies/index-name"
GET_STUDIES_INDEXED_EQUIPMENTS_INDEX_NAME = STUDY_SERVER_URL + "/supervision/equipments/index-name"
GET_STUDIES_INDEXED_TOMBSTONED_EQUIPMENTS_INDEX_NAME = STUDY_SERVER_URL + "/supervision/tombstoned-equipments/index-name"
GET_ALL_ORPHAN_INDEXED_EQUIPMENTS_NETWORK_UUIDS = STUDY_SERVER_URL + "/supervision/orphan_indexed_network_uuids"
REINDEX_STUDY_AND_EQUIPMENTS = STUDY_SERVER_URL + "/supervision/studies/{studyUuid}/reindex"

ES_FORCE_MERGE = "{elasticsearchHost}/{indexName}/_forcemerge"

# GRAFANA
GRAFANA_URL = HTTP_PROTOCOL + GRAFANA_HOSTNAME + GRAFANA_API
GRAFANA_COOKIES = {}
GRAFANA_HEADERS = {'X-Disable-Provenance': 'true', 'Cookie' : ''}

# INDEXED ELEMENTS
GET_DIRECTORY_ELEMENTS_COUNT = DIRECTORY_SERVER_URL + "/supervision/elements/indexation-count"
GET_DIRECTORY_ELEMENTS_INDEX_NAME = DIRECTORY_SERVER_URL + "/supervision/elements/index-name"
RECREATE_ELEMENTS_INDEX = DIRECTORY_SERVER_URL + "/supervision/elements/index"
REINDEX_ELEMENTS = DIRECTORY_SERVER_URL + "/supervision/elements/reindex"


# INDEXED ELEMENTS
GET_CASES_ELEMENTS_COUNT = CASE_SERVER_URL + "/supervision/cases/indexation-count"
GET_CASES_ELEMENTS_INDEX_NAME = CASE_SERVER_URL + "/supervision/cases/index-name"
RECREATE_CASES_ELEMENTS_INDEX = CASE_SERVER_URL + "/supervision/cases/index"
REINDEX_CASES_ELEMENTS = CASE_SERVER_URL + "/supervision/cases/reindex"

# INDEXED MODIFICATIONS
GET_MODIFICATIONS_COUNT = MODIFICATION_SERVER_URL + "/supervision/network-modifications/indexation-count"
GET_MODIFICATIONS_TO_INDEX_COUNT = MODIFICATION_SERVER_URL + "/supervision/network-modifications/to-reindex-count"
GET_MODIFICATIONS_INDEX_NAME = MODIFICATION_SERVER_URL + "/supervision/network-modifications/index-name"
RECREATE_MODIFICATIONS_INDEX = MODIFICATION_SERVER_URL + "/supervision/network-modifications/index"
REINDEX_MODIFICATIONS = MODIFICATION_SERVER_URL + "/supervision/network-modifications/reindex?networkUuid={networkUuid}"
GET_MODIFICATIONS_NETWORK_UUIDS = MODIFICATION_SERVER_URL + "/supervision/network-modifications/network-uuids"
PUT_COMPOSITES = MODIFICATION_SERVER_URL + "/network-composite-modifications/{uuid}"
GET_GROUPS_WITH_REFERENCES_IN_COMPOSITES = MODIFICATION_SERVER_URL + "/supervision/composite-sharing-links/groups"
RECREATE_COMPOSITE_SHARING_LINKS = MODIFICATION_SERVER_URL + "/supervision/composite-sharing-links/recreate"

# CASES
GET_ALL_CASES = CASE_SERVER_URL + "/supervision/cases"
DELETE_CASES = CASE_SERVER_URL + "/cases"
GET_CASE = CASE_SERVER_URL + "/cases/{caseUuid}"
S3_IMPORT_CASE = S3_MIGRATION_CASE_SERVER_URL + "/migration/cases"
S3_EXISTS_CASE = S3_MIGRATION_CASE_SERVER_URL + "/cases/{caseUuid}/exists"
