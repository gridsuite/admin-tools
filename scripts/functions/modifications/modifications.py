#
# Copyright (c) 2026, RTE (http://www.rte-france.com)
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#

import requests
import constant

#
# @author Maissa Souissi <maissa.souissi at rte-france.com>
#

def recreate_modification_references_sharing_links():
    response = requests.post(constant.RECREATE_MODIFICATION_REFERENCES_SHARING_LINKS, headers=constant.SUPERVISION_USER_ID_HEADERS, timeout=600)
    response.raise_for_status()
    return response.json()
